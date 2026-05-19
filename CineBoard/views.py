from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Film, Genre, Comment, VipBooking
from .forms import FilmForm, RegisterForm, CommentForm, VipBookingForm
from django.contrib.auth.forms import AuthenticationForm

class FilmListView(ListView):
    model = Film
    template_name = 'films/film_list.html'
    context_object_name = 'films'

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        genre_id = self.request.GET.get('genre', '')
        
        if search_query:
            queryset = queryset.filter(title__icontains=search_query)
        if genre_id:
            queryset = queryset.filter(genres__id=genre_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = Genre.objects.all()
        return context


class FilmDetailView(DetailView):
    model = Film
    template_name = 'films/film_detail.html'
    context_object_name = 'film'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all()
        context['comment_form'] = CommentForm()
        return context


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.film_id = self.kwargs['film_id']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('film_detail_view', kwargs={'id': self.kwargs['film_id']})


class VipBookingCreateView(LoginRequiredMixin, CreateView):
    model = VipBooking
    form_class = VipBookingForm
    template_name = 'films/vip_booking_form.html'
    success_url = reverse_lazy('film_list_view')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class FilmCreateView(CreateView):
    model = Film
    form_class = FilmForm
    template_name = 'films/film_form.html'
    success_url = reverse_lazy('film_list_view')


class FilmUpdateView(UpdateView):
    model = Film
    form_class = FilmForm
    template_name = 'films/film_form.html'
    success_url = reverse_lazy('film_list_view')


class FilmDeleteView(DeleteView):
    model = Film
    template_name = 'films/film_confirm_delete.html'
    success_url = reverse_lazy('film_list_view')


class UserRegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'films/register.html'
    success_url = reverse_lazy('login_view')


class UserLoginView(LoginView):
    form_class = AuthenticationForm
    template_name = 'films/login.html'
    
    def get_success_url(self):
        return reverse_lazy('film_list_view')


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('film_list_view')