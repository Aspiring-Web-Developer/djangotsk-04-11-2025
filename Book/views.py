from django.shortcuts import HttpResponse
from .models import Book_Models
from rest_framework.views import APIView
from .serializers import *
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

# Create your views here.

class Book_Api(APIView):
    def post(self,request):
        book_serialize=Book_serializers(data=request.data)
        if book_serialize.is_valid():
            print("valid")
            book_serialize.save()
        return Response ({"msg":"saved","data":book_serialize.data})
    def get (self,request):
        book=Book_Models.objects.all()
        print(book)
        Book_serialize=Book_serializers(book,many=True)
        return Response (Book_serialize.data)

class Book_Edit_Delete(APIView):
    def get(self,request,Book_id):
        book=Book_Models.objects.get(id=Book_id)
        Book_serialize=Book_serializers(book)
        return Response(Book_serialize.data)
    def delete(self,request,Book_id):
        try:
            book=Book_Models.objects.get(id=Book_id)
            book.delete()
            Response ("The Data Deleted")
        except Book_Models.DoesNotExist:
            return Response ("The Data deleted")
    def put(self,request,Book_id):
        book=get_object_or_404(Book_Models,id=Book_id)
        Book_serialize=Book_serializers(instance=book,data=request.data)
        if Book_serialize.is_valid():
            print("valid")
            Book_serialize.save
        return Response({"msg":"ubdated","data":Book_serialize.data})