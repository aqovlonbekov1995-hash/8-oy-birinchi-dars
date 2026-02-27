from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status 
from rest_framework import permissions
from .models import Car
from .serializers import CarSerializer


class CarListAPIView(APIView):

    def get(self, request: Request):
        
        cars = Car.objects.all()
        serializer = CarSerializer(cars, many=True)
        return Response(serializer.data)
        
    def post(self, request: Request):
        serializer = CarSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        car = serializer.save

        serializer = CarSerializer(car)
        return Response({'message': 'Car Created Successfully!', 'car': serializer.data},status=201)
    

class CarDetailUpdateDeleteAPIView(APIView):
    permission_classes =[permissions.IsAuthenticated]

    def get(self, request: Request, pk=int):
            try:
                car = get_object_or_404(Car, pk=pk)
            except Exception as e:
                return Response({"message":"Car not founded"} , status=status.HTTP_404_NOT_FOUND)
            serializer =CarSerializer(Car)
            return Response(serializer.data)
        

    def patch(self, request: Request, pk:int):
        try:
            car= Car.objects.get(pk=pk)
        except Exception as i:
            return Response({"message":"Car not founded"} , status=status.HTTP_404_NOT_FOUND)
        

        serializer=CarSerializer(data=request.data, partial=True, instance=car)
        serializer.is_valid(raise_exception=True)


        car =serializer.save()
        return Response(CarSerializer(car).data)


    def delete(self, request: Request, pk):
        try :
            car = get_object_or_404(Car, pk=pk)
        except Exception as e:
            return Response({"message":"Car not found"} , status=status.HTTP_404_NOT_FOUND)
        
        car.delete()
        return Response({"message": "Car deleted successfully"},status=status.HTTP_204_NO_CONTENT)
        
    
