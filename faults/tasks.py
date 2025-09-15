from celery import shared_task
from django.utils import timezone
from .models import FaultRecord
from .whatsapp import send_whatsapp_message

@shared_task(bind=True)
def notify_fault(self, fault_id):
    """
    Celery task to notify serviceman about detected fault via WhatsApp
    """
    try:
        fault = FaultRecord.objects.get(id=fault_id)
        serviceman_phone = fault.assigned_to.phone_number  # assuming User model has phone_number
        timestamp = timezone.localtime(fault.timestamp).strftime("%Y-%m-%d %H:%M:%S")

        message = f"⚠️ Railway Fault Detected!\n\n" \
                  f"📍 Location: {fault.location}\n" \
                  f"⏰ Time: {timestamp}\n" \
                  f"🔧 Assigned To: {fault.assigned_to.username}"

        # Build image URL (must be publicly accessible or exposed via ngrok / domain)
        image_url = None
        if fault.image:
            image_url = f"http://127.0.0.1:8000{fault.image.url}"

        send_whatsapp_message(serviceman_phone, message, image_url)

        return {"status": "success", "fault_id": fault_id}
    except Exception as e:
        return {"status": "error", "error": str(e)}
