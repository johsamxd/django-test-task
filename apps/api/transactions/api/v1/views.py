from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet

class TransactionsViewSet(
    GenericViewSet,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = Post.objects.all()
    serializer_class = AdminPostSerializer
    filterset_class = TransactionsFilter