from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AIConversation, AIMessage
from .serializers import AIConversationSerializer, ChatInputSerializer
from .services.ai_service import AIService
from .services.context import build_user_context


class ChatView(APIView):
    """POST /api/ai/chat/ — assistant conversationnel personnalisé."""
    def post(self, request):
        s = ChatInputSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        conv_id = s.validated_data.get("conversation")
        message = s.validated_data["message"]

        if conv_id:
            conv = AIConversation.objects.filter(id=conv_id, user=request.user).first()
        else:
            conv = None
        if not conv:
            conv = AIConversation.objects.create(
                user=request.user, title=message[:60],
                context_snapshot=build_user_context(request.user),
            )

        history = list(conv.messages.values("role", "content"))
        AIMessage.objects.create(conversation=conv, role="user", content=message)

        answer = AIService().chat(message, history=history, context=conv.context_snapshot)
        AIMessage.objects.create(conversation=conv, role="assistant", content=answer)

        return Response({"conversation": str(conv.id), "answer": answer})


class ConversationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AIConversationSerializer

    def get_queryset(self):
        return AIConversation.objects.filter(user=self.request.user).prefetch_related("messages")
