from django.views import View
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from accounts.models import Profile
from accounts.forms import UserForm, ProfileForm, UserRegistrationForm
from django.contrib.auth import get_user_model
User = get_user_model()

class ProfileView(View): 

    def get(self, request, user_name):
        user = User.objects.get(username=user_name)        
        user_form = UserForm(instance=user)
        profile = Profile.objects.get(user=user.pk)
        profile_form = ProfileForm(instance=profile)
        uploaded_image = profile.image
        return render(request, "accounts/profile.html", {"userform":user_form, "profileform":profile_form, "uploaded_image":uploaded_image})

    def post(self, request, user_name):
        user = User.objects.get(username=user_name)
        user_form = UserForm(request.POST, instance=user)
        profile = Profile.objects.get(user=user)
        profile_form = ProfileForm(request.POST, request.FILES, instance=profile)
        uploaded_image = profile.image
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect("index")
        return render(request, 'accounts/profile.html', {'user_form': user_form, 'profile_form': profile_form, "uploaded_image":uploaded_image})

       
class UserRegistrationView(CreateView):
    form_class = UserRegistrationForm
    template_name = 'accounts/user_registration.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        return response
    
def user_registration_view_done(request):
    return render(request, 'accounts/user_registration_done.html')