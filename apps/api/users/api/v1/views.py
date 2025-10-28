from rest_framework import status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet



from users.api.v1.serializers import (
    UserDtoSerializer,
    LoginSerializer,
    RefreshTokenSerializer,
    UserUpdatePasswordSerializer
)

class UserViewSet(GenericViewSet):
    @action(detail=False, methods=["get", "patch"], serializer_class=UserDtoSerializer)
    def me(self, request):
        serializer = UserDtoSerializer(request.user, context={"request": request})
        if request.method == "PATCH":
            serializer = UserDtoSerializer(
                request.user,
                data=request.data,
                partial=True,
                context={"request": request},
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
        return Response(serializer.data)


    @action(detail=False, methods=["post"], serializer_class=LoginSerializer, permission_classes=[permissions.AllowAny])
    def login(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        tokens = serializer.validated_data
        return Response(tokens, status=status.HTTP_200_OK)


    @action(detail=False, methods=["post"], serializer_class=RefreshTokenSerializer)
    def refresh(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)
    

    @action(
        detail=False,
        methods=["post"],
        serializer_class=UserUpdatePasswordSerializer,
    )
    def update_password(self, request):
        serializer = UserUpdatePasswordSerializer(
            self.request.user,
            data=request.data, 
            context=self.get_serializer_context(),
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
