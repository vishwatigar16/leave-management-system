from datetime import date, timedelta

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from accounts.models import Profile
from .models import Leave, LeaveBalance
from .forms import LeaveApplyForm, ManagerDecisionForm
from .models import Leave, LeaveBalance


def is_manager(user):
    try:
        return user.profile.role == 'MANAGER'
    except Profile.DoesNotExist:
        return False

@login_required
def manager_dashboard(request):
    
    if request.user.profile.role != "MANAGER":
        return redirect('dashboard')

    # Employee leave statistics
    pending_count = Leave.objects.filter(
        status="PENDING",
        user__profile__role="EMPLOYEE"
    ).count()

    approved_count = Leave.objects.filter(
        status="APPROVED",
        user__profile__role="EMPLOYEE"
    ).count()

    rejected_count = Leave.objects.filter(
        status="REJECTED",
        user__profile__role="EMPLOYEE"
    ).count()

    recent_leaves = Leave.objects.filter(
        user__profile__role="EMPLOYEE"
    ).order_by("-applied_on")[:10]

    return render(request, "leaves/manager_dashboard.html", {
        "pending_count": pending_count,
        "approved_count": approved_count,
        "rejected_count": rejected_count,
        "recent_leaves": recent_leaves,
    })


@login_required
def dashboard(request):
    """Redirect managers to manager dashboard, employees to employee dashboard."""

    # If manager → show manager dashboard
    if hasattr(request.user, 'profile') and request.user.profile.role == "MANAGER":
        return redirect('manager_dashboard')

    # Employee dashboard
    profile = getattr(request.user, 'profile', None)
    balances = LeaveBalance.objects.filter(user=request.user).select_related('leave_type')
    recent_leaves = Leave.objects.filter(user=request.user).select_related('leave_type').order_by('-applied_on')[:5]

    context = {
        'profile': profile,
        'balances': balances,
        'recent_leaves': recent_leaves,
    }
    return render(request, 'leaves/employee_dashboard.html', context)

@login_required
def apply_leave(request):
    """Any user can apply for leave (manager or employee)."""
    form = LeaveApplyForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            leave = form.save(commit=False)
            leave.user = request.user

            if leave.end_date < leave.start_date:
                form.add_error('end_date', 'End date cannot be before start date.')
            else:
                leave.status = "PENDING"
                leave.save()
                messages.success(request, "Leave applied successfully.")
                return redirect('leave_history')

    return render(request, 'leaves/apply_leave.html', {'form': form})

@login_required
def leave_history(request):
    """User can see history of their own leaves."""
    leaves = Leave.objects.filter(user=request.user).select_related('leave_type').order_by('-applied_on')
    return render(request, 'leaves/leave_history.html', {'leaves': leaves})

@login_required
def cancel_leave(request, pk):
    """User cancels a pending leave."""
    leave = get_object_or_404(Leave, pk=pk, user=request.user)
    if leave.status == 'PENDING':
        leave.status = 'CANCELLED'
        leave.save()
        messages.success(request, 'Leave cancelled successfully.')
    else:
        messages.error(request, 'Only pending leaves can be cancelled.')
    return redirect('leave_history')

@login_required
def manager_requests(request):
    """Manager sees pending leave requests of employees only."""
    if not is_manager(request.user):
        messages.error(request, 'You are not authorised to view this page.')
        return redirect('dashboard')

    pending_leaves = Leave.objects.filter(
        status='PENDING',
        user__profile__role='EMPLOYEE'
    ).select_related('user', 'leave_type').order_by('-applied_on')

    return render(request, 'leaves/manager_requests.html', {'pending_leaves': pending_leaves})

@login_required
def manager_review(request, pk):
    """Manager approves/rejects a single leave with comment and updates balance."""
    if not is_manager(request.user):
        messages.error(request, 'You are not authorised to perform this action.')
        return redirect('dashboard')

    leave = get_object_or_404(Leave, pk=pk)

    # Manager must not approve their own leave
    if leave.user == request.user:
        messages.error(request, "You cannot approve or reject your own leave. Contact admin.")
        return redirect('manager_requests')

    if request.method == 'POST':
        form = ManagerDecisionForm(request.POST, instance=leave)
        if form.is_valid():
            decision = form.cleaned_data['decision']  # 'APPROVED' or 'REJECTED'

            # remember old status so we don't double-count if re-approving
            old_status = leave.status

            leave = form.save(commit=False)
            leave.status = decision
            leave.save()

            # ⭐ ONLY when status changes from NOT APPROVED → APPROVED
            if decision == "APPROVED" and old_status != "APPROVED":
                days = (leave.end_date - leave.start_date).days + 1

                # make sure a balance record exists
                balance, _ = LeaveBalance.objects.get_or_create(
                    user=leave.user,
                    leave_type=leave.leave_type,
                    defaults={"total_days": 0, "used_days": 0}
                )

                balance.used_days += days
                balance.save()

            messages.success(request, f'Leave {decision.lower()} successfully.')
            return redirect('manager_requests')
    else:
        form = ManagerDecisionForm(instance=leave)

    return render(request, 'leaves/manager_review.html', {'leave': leave, 'form': form})


@login_required
def manager_calendar(request):
    """Team leave calendar for next 30 days (employees + managers)."""
    if not is_manager(request.user):
        messages.error(request, 'You are not authorised to view this page.')
        return redirect('dashboard')

    today = date.today()
    end_day = today + timedelta(days=30)

    leaves = Leave.objects.filter(
        Q(start_date__lte=end_day) & Q(end_date__gte=today)
    ).select_related('user', 'leave_type')

    calendar = {}
    for n in range((end_day - today).days + 1):
        d = today + timedelta(days=n)
        calendar[d] = []

    for lv in leaves:
        current = max(lv.start_date, today)
        last = min(lv.end_date, end_day)
        while current <= last:
            calendar.setdefault(current, []).append(lv)
            current += timedelta(days=1)

    day_entries = [(day, calendar.get(day, [])) for day in sorted(calendar.keys())]

    return render(request, 'leaves/manager_calendar.html', {'day_entries': day_entries})

@login_required
def manager_history(request):
    """Manager can view history of all team members' leaves."""
    if not is_manager(request.user):
        messages.error(request, 'You are not authorised to view this page.')
        return redirect('dashboard')

    leaves = Leave.objects.select_related('user', 'leave_type').order_by('-applied_on')
    return render(request, 'leaves/manager_history.html', {'leaves': leaves})


