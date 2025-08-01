from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Notification
from .serializers import NotificationSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer

    @action(detail=False, methods=['post'])
    def trigger(self, request):
        user_id = request.data.get('user_id')
        message = request.data.get('message')
        notif_type = request.data.get('type', 'in-app')
        send_notification.delay(user_id, message, notif_type)
        return Response({"status": "Notification queued"}, status=status.HTTP_202_ACCEPTED)

