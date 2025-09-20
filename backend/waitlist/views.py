from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import BetaUser, TilerCoreUser, UserRole
from django.core.exceptions import ValidationError
from django.core.validators import validate_email


class BetaUsersListView(APIView):
    def get(self, request):
        try:
            users = BetaUser.objects.all()
            users_count = users.count()

            # Return user data for frontend table
            users_data = []
            for user in users:
                users_data.append({
                    'id': user.id,
                    'email': user.email,
                    'full_name': user.full_name
                })

            return Response({
                'success': True,
                'count': users_count,
                'users': users_data,
                'message': f'Found {users_count} beta users'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=500)


class UserRegistrationView(APIView):
    def post(self, request):
        try:
            # Extract data from request
            user_name = request.data.get('user_name')
            email = request.data.get('email')
            password = request.data.get('password')
            full_name = request.data.get('full_name')
            domain = request.data.get('domain', '')
            time_zone = request.data.get('time_zone', '')
            roles = request.data.get('roles', UserRole.VIEWER)

            # Validate required fields
            if not all([user_name, email, password, full_name]):
                return Response({
                    'success': False,
                    'error': 'Missing required fields: user_name, email, password, full_name'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Validate email format
            try:
                validate_email(email)
            except ValidationError:
                return Response({
                    'success': False,
                    'error': 'Invalid email format'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Check if username already exists
            if TilerCoreUser.objects.filter(user_name=user_name).exists():
                return Response({
                    'success': False,
                    'error': 'Username already exists'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Check if email already exists
            if TilerCoreUser.objects.filter(email=email).exists():
                return Response({
                    'success': False,
                    'error': 'Email already exists'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Validate role
            if roles not in [UserRole.ADMIN, UserRole.EDITOR, UserRole.VIEWER]:
                return Response({
                    'success': False,
                    'error': f'Invalid role. Must be one of: {", ".join([UserRole.ADMIN, UserRole.EDITOR, UserRole.VIEWER])}'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Create new user
            user = TilerCoreUser(
                user_name=user_name,
                email=email,
                full_name=full_name,
                domain=domain,
                time_zone=time_zone,
                roles=roles
            )
            user.set_password(password)
            user.save()

            return Response({
                'success': True,
                'message': 'User registered successfully',
                'user': {
                    'id': user.id,
                    'user_name': user.user_name,
                    'email': user.email,
                    'full_name': user.full_name,
                    'created': user.created
                }
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
