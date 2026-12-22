from django.shortcuts import render
def churn_cal(request):
    v = float(request.POST.get('a', '0'))
    s = float(request.POST.get('b', '0'))
    ChurnRate = ((v-s)/v)*100 if request.method == 'POST' else 0
    print("Initial customer =",v)
    print("Present customer =",s)
    print("ChurnRate =",ChurnRate)
    return render(request, 'yooapp/math.html',{'v': v, 's': s, 'ChurnRate': ChurnRate})