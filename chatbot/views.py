from src.intent_engine import detect_intent
from .serializers import IntentRequestSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from src.intent_engine import build_inverted_index
from src.config import DEFAULT_INTENT_KEYWORDS

INVERTED_INDEX = build_inverted_index(DEFAULT_INTENT_KEYWORDS)
class IntentDetectionView(APIView):
    def post(self , request):
        serializer = IntentRequestSerializer(data= request.data)
        serializer.is_valid(raise_exception =True)
        message = serializer.validated_data["message"]
        result = detect_intent(text= message,inverted_index=INVERTED_INDEX)
        return Response({
            "intents":sorted(result)},
            status = 200,
        )