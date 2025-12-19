from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source="author.username", read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id","author_username","title","content","image","image_url","created_at"]
        read_only_fields = ["id","author_username","image_url","created_at"]

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None
