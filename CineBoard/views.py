from django.views.generic import ListView, CreateView, UpdateView, DeleteView, FormView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import FilmView, TagView
from .forms import FilmForm, RegistrationForm, LoginForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView

class FilmCreateView(LoginRequiredMixin, CreateView):
    model = FilmView
    form_class = FilmForm
    template_name = 'CineBoard/film_form.html'
    success_url = reverse_lazy('film_list')

class RegisterView(FormView):
    template_name = 'CineBoard/register.html'
    form_class = RegistrationForm
    success_url = reverse_lazy('film_list')

    def form_valid(self, form):
        user = form.save()
        from django.contrib.auth import login
        login(self.request, user)
        return super().form_valid(form)


class UserLoginView(LoginView):
    template_name = 'CineBoard/login.html'
    authentication_form = LoginForm


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')


class FilmListView(ListView):
    model = FilmView
    template_name = 'CineBoard/film_list.html'
    context_object_name = 'films'

    def get_queryset(self):
        queryset = FilmView.objects.all().order_by('-created_at')
        query = self.request.GET.get('q')
        tag_filter = self.request.GET.get('tag')
        if query:
            queryset = queryset.filter(title__icontains=query)
        if tag_filter:
            queryset = queryset.filter(tags__id=tag_filter)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tags'] = TagView.objects.all()
        context['query'] = self.request.GET.get('q', '')
        context['tag_filter'] = self.request.GET.get('tag', '')
        return context


class FilmCreateView(LoginRequiredMixin, CreateView):
    model = FilmView
    form_class = FilmForm
    template_name = 'CineBoard/film_form.html'
    success_url = reverse_lazy('film_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class FilmUpdateView(LoginRequiredMixin, UpdateView):
    model = FilmView
    form_class = FilmForm
    template_name = 'CineBoard/film_form.html'
    success_url = reverse_lazy('film_list')

class FilmDeleteView(LoginRequiredMixin, DeleteView):
    model = FilmView
    template_name = 'CineBoard/film_confirm_delete.html'
    success_url = reverse_lazy('film_list')
