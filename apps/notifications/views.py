from rest_framework import viewsets, permissions, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Notification
from .serializers import NotificationSerializer
from .services import push_notification

class NotificationViewSet(mixins.ListModelMixin,
                          mixins.RetrieveModelMixin,
                          mixins.CreateModelMixin,
                          viewsets.GenericViewSet):
    
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        n = serializer.save(user=self.request.user)
        push_notification(
            self.request.user.id,
            event={
                "type": "notification",
                "data": {
                    "id": n.id,
                    "title": n.title,
                    "body": n.body,
                    "created_at": n.created_at.isoformat(),
                },
            },
        )

    @action(detail=True, methods=["post"])
    def mark_read(self, request, pk=None):
        n = self.get_queryset().get(pk=pk)
        n.is_read = True
        n.save(update_fields=["is_read"])
        return Response({"status": "ok"})
