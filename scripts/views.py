from django.shortcuts import get_object_or_404
from .serializers import ScriptSerializer
from rest_framework.views import APIView
from .models import Script
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, extend_schema_view

# Create your views here.
@extend_schema(tags=['Scripts'])
@extend_schema_view(
    get = extend_schema(
        summary = "List all scripts"
    ),
    post = extend_schema(
        summary = "Create a new script"
    )
)
class ScriptList(APIView):

    serializer_class = ScriptSerializer

    def get(self, request):
        scripts = Script.objects.all()
        serializer = ScriptSerializer(scripts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ScriptSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(tags=['Scripts'])
@extend_schema_view(
    get = extend_schema(
        summary = "Get a script"
    ),
    put = extend_schema(
        summary = "Update a script"
    ),
    delete = extend_schema(
        summary = "Delete a script"
    )
)
class ScriptDetail(APIView):

    serializer_class = ScriptSerializer

    def get(self, request, pk):
        script = get_object_or_404(Script, pk=pk)
        serializer = ScriptSerializer(script)
        return Response(serializer.data)
    
    def put(self, request, pk):
        script = get_object_or_404(Script, pk=pk)
        serializer = ScriptSerializer(script, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        script = get_object_or_404(Script, pk=pk)
        script.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
