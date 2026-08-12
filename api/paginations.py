from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination




class CustomPagination(LimitOffsetPagination):
    page_size_query_param = 'page_size'
    page_query_param = 'page-num'
    max_page_size = 1
    
    def get_paginated_response(self, data):
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link()
            },
            'count': self.count,
            'results': data
        })