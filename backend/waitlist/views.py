from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import BetaUser


class BetaUsersListView(APIView):
    def get(self, request):
        try:
            users = BetaUser.objects.all()
            users_count = users.count()

            # Simple test first - just return count
            return Response({
                'success': True,
                'count': users_count,
                'message': f'Found {users_count} beta users'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=500)
