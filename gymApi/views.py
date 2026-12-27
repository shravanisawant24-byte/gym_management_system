from django.shortcuts import render, redirect, get_object_or_404
from .models import GymMembership
from .forms import GymMembershipForm

def gym_list(request):
    members = GymMembership.objects.all()
    return render(request, 'gym_list.html', {'members': members})

def gym_create(request):
    form = GymMembershipForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('gym_list')
    return render(request, 'gym_form.html', {'form': form, 'title': 'Add Member'})

def gym_update(request, pk):
    member = get_object_or_404(GymMembership, pk=pk)
    form = GymMembershipForm(request.POST or None, instance=member)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('gym_list')
    return render(request, 'gym_form.html', {'form': form, 'title': 'Edit Member'})

def gym_delete(request, pk):
    member = get_object_or_404(GymMembership, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect('gym_list')
    return render(request, 'gym_delete.html', {'member': member})