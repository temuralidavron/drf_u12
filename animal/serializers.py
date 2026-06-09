from rest_framework import serializers
from .models import Animal, GenderChoise, Category







class AnimalSerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    title=serializers.CharField(max_length=40)
    age=serializers.IntegerField()
    # gender=serializers.ChoiceField(choices=GenderChoise)

    # def validate_age(self, value):
    #     print(value,type(value))
    #     if value < 0:
    #         raise serializers.ValidationError("Yosh manfiy bo‘lishi mumkin emas.")
    #     return value-1

    def validate(self, attrs):
        print('elshod')
        if attrs["title"] == 'yomon':
            raise serializers.ValidationError("Bunday hayvon mavjud emas")
        if int(attrs['age'])<=4:
            print('salom')
            raise serializers.ValidationError("Bu yoshdagi hayvonlarni boqib bo'lmaydi")
        return attrs

    def create(self, validated_data):
        # print(validated_data)
        # print('el')
        return Animal(**validated_data)

    def update(self, instance, validated_data):
        instance.title=validated_data.get('title',instance.title)
        instance.age=validated_data.get('age',instance.age)
        instance.gender=validated_data.get('gender',instance.gender)
        instance.save()
        return instance


class AnimalModelSerializers(serializers.ModelSerializer):
    class Meta:
        model=Animal
        fields=[
            'title',
            'age',
            'gender'
        ]


class AnimalListSerializer(serializers.ModelSerializer):
    # id = serializers.IntegerField(read_only=True)
    # title = serializers.CharField(max_length=40)
    # age = serializers.IntegerField()
    # gender = serializers.ChoiceField(choices=GenderChoise)
    # cat_id=serializers.SerializerMethodField()
    name=serializers.SerializerMethodField()

    class Meta:
        model=Animal
        fields=[
            'id',
            'title',
            'age',
            'gender',
            'cat_id',
            'name'

        ]

    def get_name(self,obj):
        data=obj.cat_id
        if data:

            return data.title









    def get_cat_id(self):
        if self.cat_id:
            return self.cat_id


class CategorySerializer(serializers.ModelSerializer):
    animals=AnimalSerializer(many=True,read_only=True)
    class Meta:
        model = Category
        fields = [
            'id',
            'title',
            'animals'
        ]



# hayvon=Animal(title='it',age=2)
# hayvon.save()
# serializers=AnimalSerializer(hayvon)
# serializers.data
