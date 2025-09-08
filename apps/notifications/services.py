from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

_GROUP_FMT = "user_{id}"

def _group_for(user_id: int) -> str:
    return _GROUP_FMT.format(id=user_id)

def push_notification(user_id: int, *, event: dict) -> None:
   
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        _group_for(user_id),
        {"type": "notify", "payload": event},
    )
