from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Genders, Users
from django.contrib.auth.hashers import make_password
from django.core.paginator import Paginator
import os

def gender_list(request):
    try:
        genders = Genders.objects.all()
        return render(request, 'gender/GenderList.html', {'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error occurred during load genders: {e}')

def add_gender(request):
    try:
        if request.method == 'POST':
            gender = request.POST.get('gender', '').strip()

            if not gender:
                messages.error(request, 'Gender field is required.')
                return redirect('/gender/add/')

            Genders.objects.create(gender=gender)
            messages.success(request, 'Gender added successfully!')
            return redirect('/gender/list')
        else:
            return render(request, 'gender/AddGender.html')
    except Exception as e:
        return HttpResponse(f'Error occurred during add gender: {e}')

def edit_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)
        if request.method == 'POST':
            gender = request.POST.get('gender', '').strip()

            if not gender:
                messages.error(request, 'Gender field is required.')
                return redirect(f'/gender/edit/{genderId}/')

            genderObj.gender = gender
            genderObj.save()
            messages.success(request, 'Gender updated successfully!')
            return redirect('/gender/list')

        return render(request, 'gender/EditGender.html', {'gender': genderObj})
    except Exception as e:
        return HttpResponse(f'Error occurred during edit gender: {e}')

def delete_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)
        if request.method == 'POST':
            genderObj.delete()
            messages.success(request, 'Gender deleted successfully!')
            return redirect('/gender/list')

        return render(request, 'gender/DeleteGender.html', {'gender': genderObj})
    except Exception as e:
        return HttpResponse(f'Error occurred during delete gender: {e}')


def user_list(request):
    try:
        search = request.GET.get('search', '').strip()
        users = Users.objects.select_related('gender').order_by('full_name')

        if search:
            users = users.filter(full_name__icontains=search) | \
                    users.filter(email__icontains=search) | \
                    users.filter(username__icontains=search) | \
                    users.filter(address__icontains=search) | \
                    users.filter(contact_number__icontains=search)

        paginator = Paginator(users, 15)  # 15 rows per page
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'user/UserList.html', {
            'users': page_obj,
            'search': search,
            'page_obj': page_obj,
        })
    except Exception as e:
        return HttpResponse(f'Error occurred during load users: {e}')

def add_user(request):
    try:
        if request.method == 'POST':
            profilePic     = request.FILES.get('profile_pic')
            fullName       = request.POST.get('full_name', '').strip()
            gender         = request.POST.get('gender', '').strip()
            birthDate      = request.POST.get('birth_date', '').strip()
            address        = request.POST.get('address', '').strip()
            contactNumber  = request.POST.get('contact_number', '').strip()
            email          = request.POST.get('email', '').strip()
            username       = request.POST.get('username', '').strip()
            password       = request.POST.get('password', '')
            confirmPassword = request.POST.get('confirm_password', '')

            errors = []
            if not fullName:       errors.append('Full Name is required.')
            if not gender:         errors.append('Gender is required.')
            if not birthDate:      errors.append('Birth Date is required.')
            if not address:        errors.append('Address is required.')
            if not contactNumber:  errors.append('Contact Number is required.')
            if not username:       errors.append('Username is required.')
            if not password:       errors.append('Password is required.')

            if password and confirmPassword and password != confirmPassword:
                errors.append('Password and Confirm Password do not match.')

            if username and Users.objects.filter(username=username).exists():
                errors.append('Username already exists. Please choose another.')

            if errors:
                for error in errors:
                    messages.error(request, error)
                return redirect('/user/add/')

            Users.objects.create(
                profile_pic    = profilePic,
                full_name      = fullName,
                gender         = Genders.objects.get(pk=gender),
                birth_date     = birthDate,
                address        = address,
                contact_number = contactNumber,
                email          = email,
                username       = username,
                password       = make_password(password),
            )

            messages.success(request, 'User added successfully!')
            return redirect('/user/add/')

        else:
            genders = Genders.objects.all()
            return render(request, 'user/AddUser.html', {'genders': genders})

    except Exception as e:
        return HttpResponse(f'Error occurred during add user: {e}')

def edit_user(request, userId):
    try:
        userObj = Users.objects.get(pk=userId)
        if request.method == 'POST':
            fullName      = request.POST.get('full_name', '').strip()
            gender        = request.POST.get('gender', '').strip()
            birthDate     = request.POST.get('birth_date', '').strip()
            address       = request.POST.get('address', '').strip()
            contactNumber = request.POST.get('contact_number', '').strip()
            email         = request.POST.get('email', '').strip()
            username      = request.POST.get('username', '').strip()
            password      = request.POST.get('password', '')
            confirmPassword = request.POST.get('confirm_password', '')
            newProfilePic = request.FILES.get('profile_pic')

            errors = []
            if not fullName:      errors.append('Full Name is required.')
            if not gender:        errors.append('Gender is required.')
            if not birthDate:     errors.append('Birth Date is required.')
            if not address:       errors.append('Address is required.')
            if not contactNumber: errors.append('Contact Number is required.')
            if not username:      errors.append('Username is required.')

            if password and password != confirmPassword:
                errors.append('Password and Confirm Password do not match.')

            if username and Users.objects.filter(username=username).exclude(pk=userId).exists():
                errors.append('Username already exists. Please choose another.')

            if errors:
                for error in errors:
                    messages.error(request, error)
                return redirect(f'/user/edit/{userId}/')

            userObj.full_name      = fullName
            userObj.gender         = Genders.objects.get(pk=gender)
            userObj.birth_date     = birthDate
            userObj.address        = address
            userObj.contact_number = contactNumber
            userObj.email          = email
            userObj.username       = username

            if password:
                userObj.password = make_password(password)

            if newProfilePic:
                if userObj.profile_pic:
                    old_path = userObj.profile_pic.path
                    if os.path.exists(old_path):
                        os.remove(old_path)
                userObj.profile_pic = newProfilePic

            userObj.save()
            messages.success(request, 'User updated successfully!')
            return redirect('/user/list/')

        genders = Genders.objects.all()
        return render(request, 'user/EditUser.html', {
            'user': userObj,
            'genders': genders,
        })
    except Exception as e:
        return HttpResponse(f'Error occurred during edit user: {e}')

def delete_user(request, userId):
    try:
        userObj = Users.objects.get(pk=userId)
        if request.method == 'POST':
            if userObj.profile_pic:
                pic_path = userObj.profile_pic.path
                if os.path.exists(pic_path):
                    os.remove(pic_path)
            userObj.delete()
            messages.success(request, 'User deleted successfully!')
            return redirect('/user/list/')

        return render(request, 'user/DeleteUser.html', {'user': userObj})
    except Exception as e:
        return HttpResponse(f'Error occurred during delete user: {e}')