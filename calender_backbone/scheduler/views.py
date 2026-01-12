from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task
from .serializer import TaskSerializer

# Add Task
@api_view(['POST'])
def add_task(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"success": True, "task": serializer.data})
    return Response({"success": False, "error": serializer.errors})

# Get Schedule
@api_view(['GET'])
def get_day_schedule(request):
    date = request.GET.get('date')
    tasks = Task.objects.filter(date=date)
    booked = [{"start": t.start_time.strftime("%H:%M"), "end": t.end_time.strftime("%H:%M"), "title": t.title} for t in tasks]

    # Calculate free hours dynamically
    free = []
    last_end = "00:00"
    for t in sorted(booked, key=lambda x: x['start']):
        if t['start'] > last_end:
            free.append({"start": last_end, "end": t['start']})
        last_end = t['end']
    if last_end < "24:00":
        free.append({"start": last_end, "end": "24:00"})

    return Response({"date": date, "booked_hours": booked, "free_hours": free})
