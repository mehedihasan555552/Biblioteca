from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import *
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def index(request):
    return render(request, 'index.html')


def register(request):
    form = CreateUserForm()
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user=form.save()
            username = form.cleaned_data.get('username')
            messages.success(request,'Account was created for ' + username)
            return redirect('login')
    context={'form':form}
    return render(request,'register.html',context)



def userlogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username = username, password = password)
        if user is not None:
            login(request,user)
            return redirect('index')

        else:
            messages.info(request,'username or password incorrect.')
    context={}
    return render(request, 'login.html',context)



def userlogout(request):
    logout(request)
    return redirect('login')


from django.http import HttpResponseForbidden
from functools import wraps

# Custom decorator to check if the user is an admin
def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            return HttpResponseForbidden("You don't have permission to access this page.")
        return view_func(request, *args, **kwargs)
    return _wrapped_view


@login_required
@admin_required
def Add_Books(request):
    #get all files from database
    allbooks = Book.objects.all()
    form = AddBooks()
    if request.method == 'POST':
        form = AddBooks(request.POST)
        if form.is_valid():
            form.save()
            #show success message
            messages.success(request, 'Book added Successfully.')
            return redirect('add_books')
  
    context={'form':form,'allbooks':allbooks}
  
    return render(request, "addbook.html", context)

@login_required
@admin_required
def Add_BooksDeleteView(request, pk):
    #get object with id
    file = get_object_or_404(Book, id=pk)
    #If file exists then file deleted
    if file:
        file.delete()
        #show success message
        messages.success(request, 'Book was successfully deleted!')
    return redirect('add_books')


@login_required
def AllBooks(request):
    # Get all books
    books = Book.objects.all()
    
    # Get reservations for the current user
    if request.user.is_authenticated:
        reserved_book_ids = Reserve.objects.filter(user=request.user).values_list('book_id', flat=True)
    else:
        reserved_book_ids = []

    context = {'books': books, 'reserved_book_ids': reserved_book_ids}
    return render(request, 'allbooks.html', context)


@login_required
def Search(request):
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            books = Book.objects.order_by('-created').filter(Q(title__icontains=keyword) | Q(author__icontains=keyword))
    context = {
        'books': books,
    }
    return render(request, 'allbooks.html', context)


@login_required
def reserve(request, pk):
    
    # Retrieve the book instance
    book = get_object_or_404(Book, id=pk)

    # Check if the user is banned
    if BannedUser.objects.filter(user=request.user).exists():
        return HttpResponse("Sorry, you are banned and cannot reserve a book.")  # Render a page indicating the user is banned

    if request.method == 'POST':
        form = ReserveForm(request.POST)
        if form.is_valid():
            reserve_instance = form.save(commit=False)
            reserve_instance.book = book  # Set the book instance
            reserve_instance.user = request.user
            reserve_instance.save()
            messages.success(request, 'You have Reserved a Book Successfully.')
            return redirect('allbooks')  # Redirect to all books page or any other page
    else:
        form = ReserveForm()

    

    context = {'form': form}
    return render(request, 'reserve.html', context)
	
	

	
@login_required
def Unreserve(request):
    if request.user.is_authenticated:
        # Get all reservations made by the current user
        user_reservations = Reserve.objects.filter(user=request.user)
        
       
        context = {'user_reservations': user_reservations}
        return render(request, 'unreserved.html', context)
    


@login_required
def unreserve(request, pk):
    # Retrieve the reservation instance or return 404 if not found
    reservation = get_object_or_404(Reserve, id=pk)

    # Check if the user is the owner of the reservation
    if reservation.user != request.user:
        return HttpResponse("You are not authorized to perform this action.")

    # Delete the reservation
    reservation.delete()
    messages.success(request, 'You have return Book Successfully.')

    return redirect('allbooks')  # Redirect to all books page or any other page
    

@login_required
@admin_required
def AllUser(request):
    # Get all books
    users = BannedUser.objects.all()

    context = {'users': users}
    return render(request, 'allusers.html', context)

@login_required
@admin_required
def UnbanUser(request,pk):
    # Get all books
    unban = BannedUser.objects.get(id=pk)
    if unban:
        unban.delete()
        return redirect('alluser')

   