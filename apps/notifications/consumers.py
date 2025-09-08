from channels.generic.websocket import AsyncJsonWebsocketConsumer

class NotificationConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        user = self.scope.get("user")
        if not user or user.is_anonymous:
            await self.close(code=4001)
            return

        self.user_id = int(user.id)
        self.group = f"user_{self.user_id}"

        await self.channel_layer.group_add(self.group, self.channel_name)
        await self.accept()
        await self.send_json({"type": "hello", "data": {"user_id": self.user_id}})

    async def disconnect(self, code: int):
        if hasattr(self, "group"):
            await self.channel_layer.group_discard(self.group, self.channel_name)

    # called via group_send(type="notify")
    async def notify(self, event):
        await self.send_json(event["payload"])
