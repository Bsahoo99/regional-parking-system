from django.shortcuts import render, redirect
from django.views import View
from .models import Ticket, Region


class HomeView(View):

    def get(self, request):
        regions = Region.objects.all()
        return render(request, 'home.html', {'regions': regions})

    def post(self, request):
        time_str = request.POST['time']
        street_address = request.POST['street_address']
        region_id = request.POST['region']
        region = Region.objects.get(pk=region_id)

        # Convert time_str to a datetime object
        from datetime import datetime
        time = datetime.strptime(time_str, '%Y-%m-%dT%H:%M')

        # Extract the day of the week
        day_of_week = time.strftime('%A')

        # Create a Ticket object and save it to the database
        ticket = Ticket(time=time,
                        street_address=street_address,
                        day_of_week=day_of_week,
                        region=region)
        ticket.save()

        return redirect('history')


class HistoryView(View):

    def get(self, request):
        regions = Region.objects.all()
        return render(request, 'history.html', {'regions': regions})

    def post(self, request):
        region_id = request.POST['region']
        day_of_week = request.POST['day_of_week']
        region = Region.objects.get(pk=region_id)
        regions = Region.objects.all()
        tickets = Ticket.objects.filter(day_of_week=day_of_week, region=region)
        return render(request, 'history.html', {
            'tickets': tickets,
            'regions': regions
        })
