from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import FaultRecord, TaskStatus
from .serializers import FaultRecordSerializer, TaskStatusSerializer
from django.conf import settings
import os

# -------------------------
# Dashboard & Pages
# -------------------------
def home(request):
    return render(request, "home.html")

def task_status(request):
    return render(request, "task_status.html")

def dashboard(request):
    all_faults = FaultRecord.objects.all().order_by("-timestamp")
    all_tasks = TaskStatus.objects.all().order_by("-timestamp")

    # ✅ Filter only those faults whose image file actually exists
    valid_faults = []
    for f in all_faults:
        if f.image:  # DB me image path hai?
            file_path = os.path.join(settings.MEDIA_ROOT, str(f.image))
            if os.path.exists(file_path):  # sirf existing files
                valid_faults.append(f)

    # Pagination for faults
    paginator = Paginator(valid_faults, 20)  # 20 per page
    page_number = request.GET.get("fault_page")
    faults = paginator.get_page(page_number)

    # Pagination for tasks
    task_paginator = Paginator(all_tasks, 10)
    task_page_number = request.GET.get("task_page")
    tasks = task_paginator.get_page(task_page_number)

    return render(request, "dashboard.html", {"faults": faults, "tasks": tasks})


# -------------------------
# API Views
# -------------------------
class FaultListView(generics.ListAPIView):
    queryset = FaultRecord.objects.all().order_by("-timestamp")
    serializer_class = FaultRecordSerializer

class TaskStatusListView(generics.ListAPIView):
    queryset = TaskStatus.objects.all().order_by("-timestamp")
    serializer_class = TaskStatusSerializer


# -------------------------
# Assign / Confirm Fault API
# -------------------------
@api_view(["POST"])
def assign_fault(request, pk):
    fault = get_object_or_404(FaultRecord, pk=pk)
    user_id = request.data.get("user_id")
    if user_id:
        fault.assigned_to_id = user_id
        fault.status = "assigned"
        fault.save()
        return Response(
            {"message": f"Fault {fault.id} assigned to user {user_id}"},
            status=status.HTTP_200_OK,
        )
    return Response({"error": "user_id required"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def confirm_fault(request, pk):
    fault = get_object_or_404(FaultRecord, pk=pk)
    user_input = request.data.get("confirmed")
    if user_input is not None:
        fault.confirmed = bool(user_input)
        fault.save()
        return Response({"message": f"Fault {fault.id} confirmed: {fault.confirmed}"})
    return Response({"error": "confirmed parameter required"}, status=status.HTTP_400_BAD_REQUEST)
