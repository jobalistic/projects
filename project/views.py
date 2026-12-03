from django.shortcuts import render,redirect,get_object_or_404
from django.db import transaction
from decimal import Decimal, InvalidOperation
from project.models import BankAccount
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from project.forms import BankAccountForm,LoginForm,UserRegistry
import random

def get_amount(request):
    try:
        amount = Decimal(request.POST.get('amount','').strip())
        if not amount.is_finite() or amount <= 0:
            return None
        if amount > Decimal('9999999999.99'):
            return None
        if amount != amount.quantize(Decimal('0.01')):
            return None
        return amount
    except(InvalidOperation,ValueError):
        return None

@login_required
def deposit(request):
    if request.method == 'POST':
        amount = get_amount(request)
        if amount is None:
            return render(request,'deposit.html',{'error':'please enter a valid amount'})
        with transaction.atomic():
            account = get_object_or_404(BankAccount.objects.select_for_update(),user=request.user)
            account.acc_ball += amount
            account.save(update_fields = ['acc_ball'])
        return redirect('index')
    return render(request,'project/deposit.html')

@login_required
def withdraw(request):
    if request.method == 'POST':
        amount = get_amount(request)
        if amount is None:
            return render(request,'project/withdraw.html',{'error':'please enter a valid amount'})
        with transaction.atomic():
            account = get_object_or_404(BankAccount.objects.select_for_update(),user=request.user)
            if amount >  account.acc_ball:
                return render(request,'project/withdraw.html',{'error':'Insufficient funds!'})
            else:
                account.acc_ball -= amount
                account.save(update_fields = ['acc_ball'])
        return redirect('index')
    return render(request,'project/withdraw.html')


@login_required
def transfer(request):
    if request.method == 'POST':
        account_number = request.POST.get('account_number','').strip()
        amount = get_amount(request)
        if amount is None:
            return render(request,'project/transfer.html',{'error':'please enter a valid amount.'})
        if not account_number:
            return render(request,'project/transfer.html',{'error':'please enter the recipient account number.'})
        with transaction.atomic():
            sender = get_object_or_404(BankAccount.objects.select_for_update(),user = request.user)
            recipient = BankAccount.objects.filter(acc_no = account_number).first()
            if recipient is None:
                return render(request,'project/transfer.html',{'error':'recipient account not found'})
            if sender.pk == recipient.pk:
                return render(request,'project/trnsfer.html',{'error':'you cannot transfer money to yourself'})
            if amount > sender.acc_ball:
                return render(request,'project/transfer.html',{'error':'insufficient ballance!'})
            recipient = BankAccount.objects.select_for_update().get(pk = recipient.pk)
            sender.acc_ball -= amount
            recipient.acc_ball =+ amount
            sender.save(update_fields = ['acc_ball'])
            recipient.save(update_fields = ['acc_ball'])
        return redirect('index')
    return render(request,'project/transfer.html')

@login_required
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = LoginForm()
    return render(request,'project/login.html',{'form':form})



@login_required
def dashboard(request):
    account, created = BankAccount.objects.get_or_create(user=request.user,defaults={'acc_ball':0})
    return render(request,'project/dashboard.html',{'account':account})


@login_required
def index(request):
    account, created = BankAccount.objects.get_or_create(user=request.user,defaults={'acc_ball':0})
    return render(request,'project/index.html',{'account':account})


def sign_up(request):
    if request.method == 'POST':
        form = UserRegistry(request.POST, request.FILES)
        user_form = UserRegistry(request.POST, request.FILES)
        account_form = BankAccountForm(request.POST, request.FILES)
        if user_form.is_valid() and account_form.is_valid():
            user = user_form.save()
            user.save()
            account = account_form.save(commit = False)
            account.user = user
            phone = account.phone
            account.acc_no = gen_acc_no(phone)
            account.save()
            return redirect('login')
    else:
        user_form = UserRegistry()
        account_form = BankAccountForm()
    return render(request,'project/register.html',{'user_form':user_form,'account_form':account_form})


def gen_acc_no(phone):
    phone = phone.strip().replace(" ","").lstrip("+")
    first_digit = phone[0]
    while True:
        rest = ''.join(random.choice('0123456789') for _ in range(9))
        acc_no = first_digit + rest
        if not BankAccount.objects.filter(acc_no = acc_no).exists():
            return acc_no



def logout(request):
    logout(request)
    return redirect('login')





