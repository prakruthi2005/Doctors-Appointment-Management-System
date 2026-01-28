from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.conf import settings
import pickle
from django.core.mail import send_mail


def index(request):
    return render(request, "index.html")

def home(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html")

def doctors(request):
    return render(request, "doctors.html")

def departments(request):
    return render(request, "departments.html")

def doctorlogin(request):

    registereddoctors = {}

    if request.method == 'POST':

        doctorusername = request.POST.get('doctorusername')
        doctorpassword = request.POST.get('doctorpassword')

        try:
            pickle_in = open("doctors.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            registereddoctors = pickledata.get('registereddoctors')

        except:
            pass

       
        #print(doctorusername)
        #print(doctorpassword)

        canDoctorLogin = False


        if len(registereddoctors)>0:
            for i in registereddoctors:
                #print(i)
                print(registereddoctors.get(i).get("password"))

                if i == doctorusername and registereddoctors.get(i).get("password") == doctorpassword:
                    print("Login Succesful.")
                    request.session["doctorusername"] = doctorusername

                    canDoctorLogin = True
                    break
                else:
                    print("please check your password")

            if canDoctorLogin:
                return redirect('doctordashboard')
            else:
                print("please create account first.")

        else:
            print("please create account first")

        

        


    return render(request, "doctorlogin.html")

def doctorsignup(request):

    registereddoctors = {}

    if request.method == 'POST':

        newdoctorusername = request.POST.get('newdoctorusername')
        newdoctorpassword = request.POST.get('newdoctorpassword')
        newdoctorconfirmpassword = request.POST.get('newdoctorconfirmpassword')

        try:
            pickle_in = open("doctors.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            registereddoctors = pickledata.get('registereddoctors')

        except:
            pass



        canCreateNewDoctor = True
        if len(registereddoctors)>0:
            for i in registereddoctors:
                if i == newdoctorusername:
                    print("doctor with this username already exist.")
                    canCreateNewDoctor = False

        #time_slots = {"slot1": "10 am to 11 am", "slot2": "11 am to 12 am",
        #"slot3": "1 pm to 2 pm", "slot4": "5 pm to 6 pm", "slot5": "6 pm to 7 pm", "slot6": "7 pm to 8 pm"}

        booked = []

        if canCreateNewDoctor:

            registereddoctors[newdoctorusername] = {"username":newdoctorusername, "password":newdoctorpassword, "booked_slots":[]}
            request.session["doctorusername"] = newdoctorusername
            send_mail(
                'Thanks to be a part of MEDICO',
                'Hi, Doctor. Thanks for become part of MEDICO.',
                settings.EMAIL_HOST_USER,
                [newdoctorusername],
                fail_silently=False,
            )
            #print(registereddoctors)

            pickle_out = open("doctors.pickle", "wb")
            pickledata = {'registereddoctors': registereddoctors}
            pickle.dump(pickledata, pickle_out)
            pickle_out.close()

            return redirect('doctordashboard')

        #print(newdoctorusername)
        #print(newdoctorpassword)
        #print(newdoctorconfirmpassword)


    return render(request, "doctorsignup.html")

def patientlogin(request):
    registeredpatients = {}

    if request.method == 'POST':

        patientusername = request.POST.get('patientusername')
        patientpassword = request.POST.get('patientpassword')

        try:
            pickle_in = open("patients.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            registeredpatients = pickledata.get('registeredpatients')

        except:
            pass

       

        canPatientLogin = False

        #print(registeredpatients)
        #print(patientpassword)

        if len(registeredpatients)>0:
            for i in registeredpatients:
                #print(i)
                #print(registeredpatients.get(i).get("password"))
                if i == patientusername and registeredpatients.get(i).get("password") == patientpassword:
                    print("Login Succesful.")
                    canPatientLogin = True
                    request.session["username"] = patientusername
                    break
                else:
                    print("please check your password")

            if canPatientLogin:
                return redirect('patientdashboard')
            else:
                print("please create account first.")

        else:
            print("please create account first")

    return render(request, "patientlogin.html")

def patientsignup(request):
    registeredpatients = {}

    if request.method == 'POST':

        newpatientusername = request.POST.get('newpatientusername')
        newpatientpassword = request.POST.get('newpatientpassword')
        newpatientconfirmpassword = request.POST.get('newpatientconfirmpassword')

        try:
            pickle_in = open("patients.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            registeredpatients = pickledata.get('registeredpatients')

        except:
            pass

        canCreateNewPatient = True
        if len(registeredpatients)>0:
            for i in registeredpatients:
                if i == newpatientusername:
                    print("patient with this username already exist.")
                    canCreateNewPatient = False

        if canCreateNewPatient:

            registeredpatients[newpatientusername] = {"username":newpatientusername, "password":newpatientpassword}

            send_mail(
                'Thanks to be a part of MEDICO',
                'Hi there. Thanks for joining. Make an appoitment with our professional doctors. Stay Healthy!',
                settings.EMAIL_HOST_USER,
                [newpatientusername],
                fail_silently=False,
            )

            print(registeredpatients)

            pickle_out = open("patients.pickle", "wb")
            pickledata = {'registeredpatients': registeredpatients}
            pickle.dump(pickledata, pickle_out)
            pickle_out.close()

            request.session["username"] = newpatientusername

            return redirect('patientdashboard')

        #print(newpatientusername)
        #print(newpatientpassword)
        #print(newpatientconfirmpassword)

    return render(request, "patientsignup.html")

def doctordashboard(request):

    if 'logout2' in request.POST:
        return redirect('/')


    d_name_list = []
    d_age_list = []
    d_address_list = []
    d_date_list = []
    d_time_list = []
    d_message_list = []
    d_status_list = []

    bookingdata = {}

    
    #print(username)
    try:

        pickle_in = open("booking.pickle", "rb")
        pickledata = pickle.load(pickle_in)
        bookingdata = pickledata.get('bookingdata')

    except:
        pass

    try:
        username = request.session["username"]
    except:
        pass

        #bookingdata[username] = {"username":username, "doctorname":doctorname, "timeslot": timeslot, "status": "NA"}
    #print(bookingdata)


    doctorusername = request.session["doctorusername"]
    print(doctorusername)
    for i in bookingdata:
        if doctorusername == bookingdata.get(i).get("doctorname"):
            d_name_list.append(bookingdata.get(i).get("username"))
            d_age_list.append(bookingdata.get(i).get("age"))
            d_address_list.append(bookingdata.get(i).get("address"))
            d_date_list.append(bookingdata.get(i).get("date"))
            d_time_list.append(bookingdata.get(i).get("timeslot"))
            d_message_list.append(bookingdata.get(i).get("message"))
            d_status_list.append(bookingdata.get(i).get("status"))
            

    request_list = list(zip(d_name_list,d_age_list,d_address_list,d_date_list,d_time_list,d_message_list,d_status_list))
    #print(request_list)

    if request.method == 'POST':

        try:
            pickle_in = open("booking.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            bookingdata = pickledata.get('bookingdata')

        except:
            pass

        approvepatientname = request.POST.get('approvepatient')
        #print(approvepatientname)

        if 'acceptbutton' in request.POST:
            send_mail(
                'Appointment Alert',
                'Hi there. Your appoitment with the doctor is Accepted.',
                settings.EMAIL_HOST_USER,
                [approvepatientname],
                fail_silently=False,
            )

            bookingdata.get(approvepatientname)["status"] = "Accepted"

        if 'rejectbutton' in request.POST:
            send_mail(
                'Appointment Alert',
                'Hi there. Your appoitment with the doctor is Rejected.',
                settings.EMAIL_HOST_USER,
                [approvepatientname],
                fail_silently=False,
            )

            bookingdata.get(approvepatientname)["status"] = "Rejected"

    
        new_status = bookingdata.get(approvepatientname).get('status')

        d_name_list.clear()
        d_age_list.clear()
        d_address_list.clear()
        d_date_list.clear()
        d_time_list.clear()
        d_message_list.clear()
        d_status_list.clear()


        for i in bookingdata:
            if doctorusername == bookingdata.get(i).get("doctorname"):
                d_name_list.append(bookingdata.get(i).get("username"))
                d_age_list.append(bookingdata.get(i).get("age"))
                d_address_list.append(bookingdata.get(i).get("address"))
                d_date_list.append(bookingdata.get(i).get("date"))
                d_time_list.append(bookingdata.get(i).get("timeslot"))
                d_message_list.append(bookingdata.get(i).get("message"))
                d_status_list.append(bookingdata.get(i).get("status"))
                

        request_list = list(zip(d_name_list,d_age_list,d_address_list,d_date_list,d_time_list,d_message_list,d_status_list))
        print(request_list)
        pickle_out = open("booking.pickle", "wb")
        pickledata = {'bookingdata': bookingdata}
        pickle.dump(pickledata, pickle_out)
        pickle_out.close()

        return render(request, "doctordashboard.html", context={"request_list":request_list})

    return render(request, "doctordashboard.html", context={"request_list":request_list})
    #return render(request, "doctordashboard.html")

def patientdashboard(request):

    bookingdata = {}
    doctors = [] #to return in select

    doctor_name_list = []
    time_slot_list = []
    status_list =[]

    #final_list = []

    if 'status' in request.POST:
        username = request.session["username"]
        try:
            pickle_in = open("booking.pickle", "rb")
            pickledata = pickle.load(pickle_in)
            bookingdata = pickledata.get('bookingdata')

        except:
            pass

        #bookingdata[username] = {"username":username, "doctorname":doctorname, "timeslot": timeslot, "status": "NA"}

        for i in bookingdata:
            if i == username:
                doctor_name_list.append(bookingdata.get(username).get("doctorname").split("@")[0])
                time_slot_list.append(bookingdata.get(username).get("timeslot"))
                status_list.append(bookingdata.get(username).get("status"))

        final_list = list(zip(doctor_name_list,time_slot_list,status_list))

        return render(request, "viewbookingstatus.html", context={"final_list":final_list})

    if 'logout' in request.POST:
        return redirect('/')

    try:
        pickle_in = open("doctors.pickle", "rb")
        pickledata = pickle.load(pickle_in)
        registereddoctors = pickledata.get('registereddoctors')

        for i in registereddoctors:
            doctors.append(i.split("@")[0])

    except:
        pass


    if request.method == 'POST':
        
        username = request.session["username"]

        name = request.POST.get('name')
        age = request.POST.get('age')
        address = request.POST.get('address')
        doctorname = request.POST.get('doctorname')
        # date = request.POST.get('date')
        # timeslot = request.POST.get('timeslot')
        # message = request.POST.get('message')

        #print("doctorname: "+doctorname)
        doctorname = doctorname+"@gmail.com"

        request.session["temp_booking_username"] = username
        request.session["temp_booking_name"] = name
        request.session["temp_booking_age"] = age
        request.session["temp_booking_address"] = address
        request.session["temp_booking_doctorname"] = doctorname

        

        return redirect("bookingpanel")

    return render(request, "patientdashboard.html", context={'register_doctor_list':doctors})

def viewbookingstatus(request):
    
    #if 'back' in request.POST:
        #return redirect('/')
    return render(request, "viewbookingstatus.html")

def bookingpanel(request):
    bookingdata = {}
    doctor_name_list = []
    time_slot_list= []
    status_list = []

    doctorname = request.session["temp_booking_doctorname"]
    try:
        pickle_in = open("doctors.pickle", "rb")
        pickledata = pickle.load(pickle_in)
        registereddoctors = pickledata.get('registereddoctors')
        print(registereddoctors)
    except:
        pass

    all_timeslots_available = ["10 am to 11 am", "11 am to 12 am", "1 pm to 2 pm", "5 pm to 6 pm", "6 pm to 7 pm", "7 pm to 8 pm"]
    current_booked_slots = registereddoctors.get(doctorname).get("booked_slots")
    
    current_available_slots = []

    for i in all_timeslots_available:
        if i not in current_booked_slots:
            current_available_slots.append(i)

    print(current_available_slots)

    if request.method == 'POST':



        username = request.session["temp_booking_username"]
        name = request.session["temp_booking_name"]
        age = request.session["temp_booking_age"]
        address = request.session["temp_booking_address"]
        doctorname = request.session["temp_booking_doctorname"]
        
        date = request.POST.get('date')
        timeslot = request.POST.get('timeslot')
        message = request.POST.get('message')

        print(timeslot)
        
        print(doctorname)
        doctor_booking_time_slot = registereddoctors.get(doctorname).get("booked_slots")
        doctor_booking_time_slot.append(timeslot)
        registereddoctors.get(doctorname)["booked_slots"] = doctor_booking_time_slot
        

        try:
            pickle_in_booking = open("booking.pickle", "rb")
            pickledata_booking = pickle.load(pickle_in_booking)
            bookingdata = pickledata_booking.get('bookingdata')

        except:
            pass

        bookingdata[username] = {"username":username, "doctorname":doctorname, "timeslot": timeslot, "status": "NA",
        "age":age, "address":address, "date":date, "message":message}

        for i in bookingdata:
            if i == username:
                doctor_name_list.append(bookingdata.get(username).get("doctorname"))
                time_slot_list.append(bookingdata.get(username).get("timeslot"))
                status_list.append(bookingdata.get(username).get("status"))

        final_list = list(zip(doctor_name_list,time_slot_list,status_list))
        print(final_list)

        send_mail(
                'Appointment Alert',
                'Hi Doctor. Patient with the Unique ID : '+username+' wants to make an appoitment with you. Kindly help!',
                settings.EMAIL_HOST_USER,
                [doctorname],
                fail_silently=False,
            )

        send_mail(
                'Appointment Alert',
                'Hi there. Your appoitment with the doctor is booked successfull. Kindly wait for doctor response.',
                settings.EMAIL_HOST_USER,
                [username],
                fail_silently=False,
            )

        pickle_out_booking = open("booking.pickle", "wb")
        pickledata_booking = {'bookingdata': bookingdata}
        pickle.dump(pickledata_booking, pickle_out_booking)
        pickle_out_booking.close()

        pickle_out = open("doctors.pickle", "wb")
        pickledata = {'registereddoctors': registereddoctors}
        pickle.dump(pickledata, pickle_out)
        pickle_out.close()

        return render(request, "viewbookingstatus.html", context={"final_list":final_list})


    return render(request, "bookingpanel.html",context={"current_available_slots":current_available_slots})