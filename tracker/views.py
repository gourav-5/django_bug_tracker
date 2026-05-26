from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required
from django.contrib.auth import login

from .models import Bug
from .forms import RegisterForm
from .forms import BugForm
from .models import Comment
from .forms import CommentForm
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


@login_required
def dashboard(request):

    bugs = Bug.objects.all()

    total_bugs = bugs.count()

    open_bugs = bugs.filter(status='Open').count()

    resolved_bugs = bugs.filter(status='Resolved').count()

    context = {
        'total_bugs': total_bugs,
        'open_bugs': open_bugs,
        'resolved_bugs': resolved_bugs
    }

    return render(
        request,
        'dashboard.html',
        context
    )


@login_required
def bug_list(request):

    bugs = Bug.objects.all()

    search = request.GET.get('search')

    priority = request.GET.get('priority')

    status = request.GET.get('status')

    if search:
        bugs = bugs.filter(
            title__icontains=search
        )

    if priority:
        bugs = bugs.filter(
            priority=priority
        )

    if status:
        bugs = bugs.filter(
            status=status
        )

    bugs = bugs.order_by('-created_at')

    return render(
        request,
        'bug_list.html',
        {'bugs': bugs}
    )

@login_required
def create_bug(request):

    if request.method == 'POST':

        form = BugForm(request.POST)

        if form.is_valid():

            bug = form.save(commit=False)

            bug.reporter = request.user

            bug.save()

            return redirect('bug_list')

    else:

        form = BugForm()

    return render(
        request,
        'bug_form.html',
        {'form': form}
    )


@login_required
def edit_bug(request, pk):

    bug = get_object_or_404(Bug, pk=pk)

    if request.method == 'POST':

        form = BugForm(
            request.POST,
            instance=bug
        )

        if form.is_valid():

            form.save()

            return redirect('bug_list')

    else:

        form = BugForm(instance=bug)

    return render(
        request,
        'bug_form.html',
        {'form': form}
    )


@login_required
def bug_detail(request, pk):

    bug = get_object_or_404(
        Bug,
        pk=pk
    )

    if request.method == 'POST':

        form = CommentForm(
            request.POST
        )

        if form.is_valid():

            Comment.objects.create(
                bug=bug,
                user=request.user,
                text=form.cleaned_data['text']
            )

            return redirect(
                'bug_detail',
                pk=pk
            )

    else:

        form = CommentForm()

    return render(
        request,
        'bug_detail.html',
        {
            'bug': bug,
            'form': form
        }
    )

@login_required
def delete_bug(request, pk):

    bug = get_object_or_404(
        Bug,
        pk=pk
    )

    bug.delete()

    return redirect('bug_list')