from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Genders

# Create your views here.

def gender_list(request):
     try: 
            genders = Genders.objects.all() # SELECT * FROM tbl_genders;

            data = {
                'genders': genders
                }

            return render(request, 'gender/GenderList.html', data)
     except Exception as e: 
            return HttpResponse(f'Error occurred during load genders: {e}')

def add_gender(request):
    try:
        if request.method == 'POST':
            gender = request.POST.get('gender')

            Genders.objects.create(gender=gender).save() # INSERT INTO tbl_genders (gender) VALUES('gender')
            messages.success(request, 'Gender added successfully!')
            return redirect('/gender/list')  # Redirect to the same form
        else:
            return render(request, 'gender/AddGender.html')

    except Exception as e:
        return HttpResponse(f'Error occurred during add gender: {e}')
    
def edit_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)

        if request.method == 'POST':
            gender = request.POST.get('gender')

            genderObj.gender = gender
            genderObj.save()

            messages.success(request, 'Gender updated successfully!')

            return redirect('/gender/list')

        data = {
            'gender': genderObj
        }

        return render(request, 'gender/EditGender.html', data)

    except Exception as e:
        return HttpResponse(f'Error occurred during edit gender: {e}')

def delete_gender(request, genderId):
    try:
        if request.method == 'POST':
           genderObj = Genders.objects.get(pk=genderId) # SELECT * FROM tbl_genders WHERE gender_id = genderId;
           genderObj.delete() # DELETE FROM tbl_genders WHERE gender_id = genderId;

           messages.success(request, 'Gender deleted successfully!')
           return redirect('/gender/list')

        else:
            genderObj = Genders.objects.get(pk=genderId) # SELECT * FROM tbl_genders WHERE gender_id = genderId;

            data = {
                'gender': genderObj
            }
            return render(request, 'gender/DeleteGender.html', data)
    except Exception as e:
        return HttpResponse(f'Error occurred during delete gender: {e}')