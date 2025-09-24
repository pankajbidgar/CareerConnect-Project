
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Recruiter, StudentUser
from datetime import date
from .models import *

from django.shortcuts import render, redirect, get_object_or_404
from .models import Job

def index(request):
    return render(request, 'index.html')



# For Admin

def admin_login(request):
    error = ""
    if request.method == 'POST':
        u = request.POST.get('username') 
        p = request.POST.get('password')  
        user = authenticate(username=u, password=p)
        try:
            if user is not None and user.is_staff:   
                login(request, user)
                error = "no"
            else:
                error = "yes"
        except:
            error = "yes"
    d = {'error': error}   # fixed typo (was 'eror')
    return render(request, 'admin_login.html', d)






def admin_home(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    
    rcount = Recruiter.objects.count()  
    scount = StudentUser.objects.count()       
    jcount = Job.objects.count()            
    acount = Apply.objects.count()              

    context = {
        'rcount': rcount,
        'scount': scount,
        'jcount': jcount,
        'acount': acount
    }
    return render(request, 'admin_home.html', context)






def recruiter_login(request):
    error = ""
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('pwd')
        user = authenticate(username=u, password=p)
        if user:
            try:
                user1 = Recruiter.objects.get(user=user)
                if user1.type == "recruiter" and user1.status != "pending":
                    login(request, user)
                    return redirect('recruiter_home')
                else:
                    error = "not"  # recruiter exists but not approved
            except Recruiter.DoesNotExist:
                error = "yes"  # no recruiter found
        else:
            error = "not"  # invalid credentials

    d = {'error': error}
    return render(request, 'recruiter_login.html', d)   # ✅ fixed (login page)


def recruiter_signup(request):
    error = ""
    if request.method == 'POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        p = request.POST.get('pwd')
        e = request.POST.get('email')
        gen = request.POST.get('gender')
        con = request.POST.get('contact')
        company = request.POST.get('company')
        i = request.FILES.get('image')  # safe

        try:
            if User.objects.filter(username=e).exists():
                error = "exists"
            else:
                user = User.objects.create_user(
                    first_name=f,
                    last_name=l,
                    username=e,
                    password=p
                )
                Recruiter.objects.create(
                    user=user,
                    mobile=con,
                    image=i,
                    gender=gen,
                    company=company,
                    type="recruiter",
                    status="pending"
                )
                error = "no"
        except Exception as ex:
            print("Signup error:", ex)
            error = "yes"

    d = {'error': error}
    return render(request, 'recruiter_signup.html', d)






from django.shortcuts import render, redirect
from django.core.exceptions import ObjectDoesNotExist
from .models import Recruiter

def recruiter_home(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')

    user = request.user
    try:
        recruiter = Recruiter.objects.get(user=user)
    except Recruiter.DoesNotExist:
        # if recruiter profile does not exist, redirect or handle gracefully
        return redirect('recruiter_signup')  

    d = {'recruiter': recruiter}
    return render(request, 'recruiter_home.html', d)




def user_home(request):
    if not request.user.is_authenticated:
        return redirect('user_login')
    return render(request, 'user_home.html')


def user_login(request):
    error = ""
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('pwd')
        user = authenticate(username=u, password=p)
        if user:
            try:
                user1 = StudentUser.objects.get(user=user)
                if user1.type == "student":
                    login(request, user)
                    return redirect('user_home')
                else:
                    error = "yes"
            except StudentUser.DoesNotExist:
                error = "yes"
        else:
            error = "yes"

    d = {'error': error}
    return render(request, 'user_login.html', d)


def user_signup(request):
    error = ""
    if request.method == 'POST':
        f = request.POST['fname']
        l = request.POST['lname']
        i = request.FILES['image']
        p = request.POST['pwd']
        e = request.POST['email']
        gen = request.POST['gender']
        con = request.POST['contact']
        try:
            user = User.objects.create_user(first_name=f, last_name=l, username=e, password=p)
            StudentUser.objects.create(user=user, mobile=con, image=i, gender=gen, type="student")
            error = "no"
        except:
            error = "yes"
    d = {'error': error}
    return render(request, 'user_signup.html', d)


def Logout(request):
    logout(request)
    return redirect('index')






def view_users(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data=StudentUser.objects.all()
    d={'data':data}
    return render(request, 'view_users.html',d)



def delete_users(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    student=User.objects.get(id=pid)
    student.delete()
  
    return redirect('view_users')





def change_status(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    error=""
    recruiter=Recruiter.objects.get(id=pid)
    if request.method=="POST":
        s=request.POST['status']
        recruiter.status=s
        try:
            recruiter.save()
            error="no"
        except:
            error="yes"


    d={'recruiter':recruiter,'error':error}
    return render(request, 'change_status.html',d)


def recruiter_accepted(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data=Recruiter.objects.filter(status='Accept')
    d={'data':data}
    return render(request, 'recruiter_accepted.html',d)


def recruiter_pending(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data=Recruiter.objects.filter(status='pending')
    d={'data':data}
    return render(request, 'recruiter_pending.html',d)


def recruiter_rejected(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data=Recruiter.objects.filter(status='Reject')
    d={'data':data}
    return render(request, 'recruiter_rejected.html',d)




def recruiter_all(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    data=Recruiter.objects.all()
    d={'data':data}
    return render(request, 'recruiter_all.html',d)



def delete_recruiter(request,pid):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    recruiter=User.objects.get(id=pid)
    recruiter.delete()
  
    return redirect('recruiter_all.html')




def change_passwordadmin(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')
    error=""
    if request.method=="POST":
        c=request.POST['currentpassword']
        n=request.POST['newpassword']
        try:
            u=User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
             
                error="no"
            else:
                error="not"

        except:
            error="yes"


    d={'error':error}
    return render(request, 'change_passwordadmin.html',d)



def change_passworduser(request):
    if not request.user.is_authenticated:
        return redirect('user_login')
    error=""
    if request.method=="POST":
        c=request.POST['currentpassword']
        n=request.POST['newpassword']
        try:
            u=User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
             
                error="no"
            else:
                error="not"

        except:
            error="yes"


    d={'error':error}
    return render(request, 'change_passworduser.html',d)


def change_passwordrecruiter(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error=""
    if request.method=="POST":
        c=request.POST['currentpassword']
        n=request.POST['newpassword']
        try:
            u=User.objects.get(id=request.user.id)
            if u.check_password(c):
                u.set_password(n)
                u.save()
             
                error="no"
            else:
                error="not"

        except:
            error="yes"


    d={'error':error}
    return render(request, 'change_passwordrecruiter.html',d)






def add_job(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error=""
    if request.method == 'POST':
        jt = request.POST.get('jobtitle')
        sd = request.POST.get('startdate')
        ed = request.POST.get('enddate')
        salary = request.POST.get('salary')
        l = request.FILES.get('logo')
        exp = request.POST.get('experience')
        loc = request.POST.get('location')
        skills = request.POST.get('skills') 
        des = request.POST.get('description') 
        creationdate= models.DateField() 
        user=request.user
        recruiter=Recruiter.objects.get(user=user)

        try:
            Job.objects.create(recruiter=recruiter,start_date=sd ,end_date=ed,title=jt,salary=salary,image=l,description=des,experience=exp,location=loc,skills=skills,creationdate=date.today())
            error="no"
        except:
            error="yes"
    d={'error':error}

    return render(request, 'add_job.html',d)






def job_list(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    
    user = request.user
    recruiter = Recruiter.objects.get(user=user)
    job = Job.objects.filter(recruiter=recruiter)


    d = {'job': job}
    return render(request, 'job_list.html', d)






# def edit_jobdetail(request,pid):
#     if not request.user.is_authenticated:
#         return redirect('recruiter_login')
#     error=""
#     job=Job.objects.get(id=pid)

#     if request.method == 'POST':
#         jt = request.POST.get('jobtitle')
#         sd = request.POST.get('startdate')
#         ed = request.POST.get('enddate')
#         salary = request.POST.get('salary')    
#         exp = request.POST.get('experience')
#         loc = request.POST.get('location')
#         skills = request.POST.get('skills') 
#         des = request.POST.get('description') 

#         job.title = jt
#         job.salary = salary
#         job.experience = exp
#         job.location = loc
#         job.skills = skills
#         job.description = des



#         try:
#             job.save()
#             error="no"
#         except:
#             error="yes"

#         if sd:
#             try:
#                 job.start_date = sd
#                 job.save()

#             except:
#                 pass

#         else:
#             pass


#         if ed:
#             try:
#                 job.end_date = ed
#                 job.save()

#             except:
#                 pass

#         else:
#             pass       
#     d={'error':error,'job':job}

#     return render(request, 'edit_jobdetail.html',d)



from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from .models import Job

def edit_jobdetail(request, pid):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')

    job = get_object_or_404(Job, id=pid)
    error = ""

    if request.method == 'POST':
        jt = request.POST.get('jobtitle')
        sd = request.POST.get('startdate')
        ed = request.POST.get('enddate')
        salary = request.POST.get('salary')
        exp = request.POST.get('experience')
        loc = request.POST.get('location')
        skills = request.POST.get('skills')
        des = request.POST.get('description')

        # update fields
        job.title = jt
        job.salary = salary
        job.experience = exp
        job.location = loc
        job.skills = skills
        job.description = des

        # convert dates
        if sd:
            try:
                job.start_date = datetime.strptime(sd, "%Y-%m-%d").date()
            except ValueError:
                error = "invalid_start_date"

        if ed:
            try:
                job.end_date = datetime.strptime(ed, "%Y-%m-%d").date()
            except ValueError:
                error = "invalid_end_date"

        # save only if no date error
        if error == "":
            try:
                job.save()
                error = "no"
            except:
                error = "yes"

    d = {'error': error, 'job': job}
    return render(request, 'edit_jobdetail.html', d)




def change_companylogo(request,pid):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    error=""
    job=Job.objects.get(id=pid)

    if request.method == 'POST':
        cl = request.Files.get('image')


        job.image = cl

        try:
            job.save()
            error="no"
        except:
            error="yes"


    d={'error':error,'job':job}

    return render(request, 'change_companylogo.html',d)









def recruiter_home(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')
    user=request.user
    recruiter=Recruiter.objects.get(user=user)
    error=""
    if request.method == 'POST':
        f = request.POST['fname']
        l = request.POST['lname']
        
        con = request.POST['contact']
        gen = request.POST['gender']

        recruiter.user.first_name = f
        recruiter.user.last_name = l
        recruiter.user.mobile = con
        recruiter.user.gender = gen


        try:
            recruiter.save()

            error="no"
        except:
            error="yes"



        try:

            i = request.POST['image']
            recruiter.image=i
            recruiter.save()

            error="no"
        except:
            pass

    d={'recruiter':recruiter,'error':error}
          
           

    return render(request, 'recruiter_home.html',d)









def user_home(request):
    user = request.user
    student = StudentUser.objects.get(user=user)
    error = ""

    if request.method == 'POST':
        f = request.POST.get('fname')
        l = request.POST.get('lname')
        con = request.POST.get('contact')
        gen = request.POST.get('gender')

    
        student.user.first_name = f
        student.user.last_name = l
        student.user.email = request.POST.get('email') 
        student.user.save()

    
        student.contact = con
        student.gender = gen

    
        if 'image' in request.FILES:
            student.image = request.FILES['image']

        try:
            student.save()
            error = "no"
        except:
            error = "yes"

    d = {'student': student, 'error': error}
    return render(request, 'user_home.html', d)




def latest_job(request):
    data=Job.objects.all().order_by('-start_date')
    d={'data':data}
    return render(request,'latest_job.html',d)




def user_latestjob(request):

    jobs = Job.objects.all().order_by('-start_date')

    student = StudentUser.objects.get(user=request.user)
    applied = Apply.objects.filter(student=student)

    
    li = [a.job.id for a in applied]

    d = {
        'data': jobs,   
        'li': li        
    }
    return render(request, 'user_latestjob.html', d)



def job_detail(request,pid):
    job=Job.objects.get(id=pid)

    d = {'job':job}
    return render(request,'job_detail.html',d)







from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentUser, Job, Apply

def applyforjob(request, pid):
    if not request.user.is_authenticated:
        return redirect('user_login')

    error = ""
    user = request.user
    student = StudentUser.objects.get(user=user)
    job = get_object_or_404(Job, id=pid)   
    today = date.today()

    if job.end_date < today:
        error = "close"
    elif job.start_date > today:
        error = "notopen"
    else:
        if request.method == 'POST':
            resume = request.FILES.get('resume')
            Apply.objects.create(
                job=job,
                student=student,
                resume=resume,
                applydate=today
            )
            error = "done"

    d = {'error': error, 'job': job}
    return render(request, 'applyforjob.html', d)











def applied_candidatelist(request):
    if not request.user.is_authenticated:
        return redirect('recruiter_login')

    data=Apply.objects.all()

 


    d={'data':data}

    return render(request, 'applied_candidatelist.html',d)




def contact(request):
    return render(request,'contact.html')







def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    job.delete()
    return redirect('job_list')  # Replace 'manage_job' with the name of your job listing





def delete_recruiterall(request, job_id):
    job = get_object_or_404(Recruiter, id=job_id)
    job.delete()
    return redirect('recruiter_all.html') 