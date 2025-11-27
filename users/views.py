from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import User
from .serializers import (
    UserRegistrationSerializer,
    BalanceIncreaseSerializer,
    UserSerializer
)


class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # Return user data without password
        user_data = UserSerializer(user).data
        return Response({
            'message': 'User created successfully',
            'user': user_data
        }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
def increase_balance(request, user_id):
    """
    POST /api/users/{user_id}/increase-balance/
    {
        "amount": 1000.00
    }
    """
    try:
        user = get_object_or_404(User, id=user_id)
        serializer = BalanceIncreaseSerializer(data=request.data)

        if serializer.is_valid():
            amount = serializer.validated_data['amount']
            user.increase_balance(amount)

            return Response({
                'message': f'Balance increased successfully by {amount}',
                'new_balance': user.balance,
                'user': UserSerializer(user).data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    except ValueError as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
def get_user_balance(request, user_id):
    """
    GET /api/users/{user_id}/balance/
    """
    user = get_object_or_404(User, id=user_id)
    return Response({
        'username': user.username,
        'balance': user.balance
    })


class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'id'