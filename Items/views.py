from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Slist, Sitem
from .forms import SlistForm, SitemForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


@login_required
def home(request):
    return render(request, 'home.html')


@login_required
def list(request):
    s = Slist.objects.all()
    return render(request, 'list.html', {'list': s})


@login_required
def detail(request, pk):
    s = get_object_or_404(Slist, pk=pk)
    items = Sitem.objects.filter(slist=s)

    if request.method == 'POST':
        form = SitemForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.slist = s
            item.save()
            return redirect('detail', pk=pk)

    else:
        form = SitemForm()

    return render(request, 'detail.html', {'slist': s,'items': items,'form': form})





@login_required
def slist_create(request):

    if request.method == 'POST':

        form = SlistForm(request.POST)

        if form.is_valid():
            shopping_list = form.save()

            return redirect('detail', pk=shopping_list.pk)

    else:
        form = SlistForm()

    return render(request, 'form.html', {
        'form': form
    })




@login_required
def slist_update(request, pk):
    s = get_object_or_404(Slist, pk=pk)
    items = Sitem.objects.filter(slist=s)

    if request.method == 'POST':
        form = SlistForm(request.POST, instance=s)

        if items.exists():
            item_form = SitemForm(request.POST, instance=items.first())
        else:
            item_form = SitemForm(request.POST)

        if form.is_valid() and item_form.is_valid():
            form.save()

            item = item_form.save(commit=False)
            item.slist = s
            item.save()

            return redirect('detail', pk=s.pk)

    else:
        form = SlistForm(instance=s)

        if items.exists():
            item_form = SitemForm(instance=items.first())
        else:
            item_form = SitemForm()

    return render(request, 'form.html', {
        'form': form,
        'item_form': item_form,
        'is_update': True
    })




@login_required
def slist_delete(request, pk):
    s = get_object_or_404(Slist, pk=pk)

    if request.method == 'POST':
        s.delete()
        return redirect('list')

    return render(request, 'delete.html', {'slist': s})



@login_required
def item_create(request, pk):
    s = get_object_or_404(Slist, pk=pk)

    if request.method == 'POST':
        form = SitemForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.slist = s
            item.save()

            return redirect('detail', pk=s.pk)
    else:
        form = SitemForm()

    return render(request, 'add.html', {
        'form': form,
        'slist': s,
        'title': 'Add New Item',
        'button': 'Add Item'
    })


@login_required
def item_update(request, pk):
    item = get_object_or_404(Sitem, pk=pk)
    s = item.slist

    if request.method == 'POST':
        form = SitemForm(request.POST, instance=item)

        if form.is_valid():
            form.save()
            return redirect('detail', pk=s.pk)
    else:
        form = SitemForm(instance=item)

    return render(request, 'add.html', {
        'form': form,
        'slist': s,
        'title': 'Update Item',
        'button': 'Update Item'
    })


def welcome(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'welcome.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('welcome')
