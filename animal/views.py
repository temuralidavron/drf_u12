from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveUpdateAPIView, RetrieveAPIView, \
    RetrieveDestroyAPIView
from .models import Animal, Category
from .serializers import AnimalSerializer, AnimalModelSerializers, AnimalListSerializer, CategorySerializer


# Create your views here.
class AnimalListAPIView(ListAPIView):
    queryset = Animal.objects.all()
    serializer_class = AnimalListSerializer

# def  get_animals(request):
#     animals=Animal.objects.all()
#     context={
#         'a':animals
#     }
#     return render(request,'list.html',context)

class AnimalCreateAPIView(CreateAPIView):
    queryset = Animal.objects.all()
    serializer_class = AnimalModelSerializers


class AnimalUpdateAPIView(RetrieveUpdateAPIView):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer


class AnimalRetrieveAPIView(RetrieveAPIView):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer

class AnimalDestroyAPIView(RetrieveDestroyAPIView):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer


class CategoryListAPIView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer