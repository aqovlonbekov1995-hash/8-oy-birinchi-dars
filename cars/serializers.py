from rest_framework import serializers
from .models import Car


class CarSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    brand_id = serializers.IntegerField()
    model_name = serializers.CharField(max_length=100)
    color = serializers.CharField(max_length=50)
    year = serializers.IntegerField()
    price = serializers.DecimalField(max_digits=12, decimal_places=2)
    engine = serializers.CharField(max_length=100)
    horsepower = serializers.IntegerField()
    transmission = serializers.CharField(max_length=50)
    fuel_type = serializers.CharField(max_length=50)
    mileage = serializers.IntegerField()
    vin_number = serializers.CharField(max_length=100)
    description = serializers.CharField()
    is_available = serializers.BooleanField()

    def create(self, validated_data):
        return Car.objects.create(**validated_data)


    def update(self, instance, validated_data):
        instance.brand_id = validated_data.get("brand_id", instance.brand_id)
        instance.model_name = validated_data.get("model_name", instance.model_name)
        instance.color = validated_data.get("color", instance.color)
        instance.year = validated_data.get("year", instance.year)
        instance.price = validated_data.get("price", instance.price)
        instance.engine = validated_data.get("engine", instance.engine)
        instance.horsepower = validated_data.get("horsepower", instance.horsepower)
        instance.transmission = validated_data.get("transmission", instance.transmission)
        instance.fuel_type = validated_data.get("fuel_type", instance.fuel_type)
        instance.mileage = validated_data.get("mileage", instance.mileage)
        instance.vin_number = validated_data.get("vin_number", instance.vin_number)
        instance.description = validated_data.get("description", instance.description)
        instance.is_available = validated_data.get("is_available", instance.is_available)

        instance.save()
        return instance