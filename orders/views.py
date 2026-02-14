from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Appointment, AppointmentStatus, Clinic
from .forms import AppointmentForm


def get_user_role(user):
    """Получение роли пользователя"""
    if user.is_superuser:
        return 'admin'
    if user.groups.filter(name='Менеджеры').exists():
        return 'manager'
    if user.groups.filter(name='Клиенты').exists():
        return 'client'
    return 'guest'


@login_required
def order_list(request):
    """Список заказов (для менеджеров и администраторов)"""
    user_role = get_user_role(request.user)

    if user_role not in ['manager', 'admin']:
        messages.error(request, 'У вас нет прав для просмотра записей.')
        return redirect('products:product_list')

    # Для клиентов показываем только их заказы
    if user_role == 'client':
        orders = Appointment.objects.filter(customer=request.user).select_related(
            'status', 'clinic', 'customer'
        )
    else:
        # Для менеджеров и админов показываем все заказы
        orders = Appointment.objects.select_related('status', 'clinic', 'customer')

    orders = orders.order_by('-appointment_date')

    # Пагинация
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'user_role': user_role,
    }

    return render(request, 'orders/order_list.html', context)


@login_required
def order_create(request):
    """Создание нового заказа (только для администраторов)"""
    if not request.user.is_superuser:
        messages.error(request, 'У вас нет прав для выполнения этого действия.')
        return redirect('orders:order_list')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись успешно создана.')
            return redirect('orders:order_list')
    else:
        form = AppointmentForm()

    return render(request, 'orders/order_form.html', {
        'form': form,
        'title': 'Добавить запись',
        'user_role': get_user_role(request.user)
    })


@login_required
def order_update(request, pk):
    """Редактирование заказа (только для администраторов)"""
    if not request.user.is_superuser:
        messages.error(request, 'У вас нет прав для выполнения этого действия.')
        return redirect('orders:order_list')

    appointment = get_object_or_404(Appointment, pk=pk)

    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись успешно обновлена.')
            return redirect('orders:order_list')
    else:
        form = AppointmentForm(instance=appointment)

    return render(request, 'orders/order_form.html', {
        'form': form,
        'appointment': appointment,
        'title': 'Редактировать запись',
        'user_role': get_user_role(request.user)
    })


@login_required
def order_delete(request, pk):
    """Удаление заказа (только для администраторов)"""
    if not request.user.is_superuser:
        messages.error(request, 'У вас нет прав для выполнения этого действия.')
        return redirect('orders:order_list')

    appointment = get_object_or_404(Appointment, pk=pk)

    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Запись успешно удалена.')
        return redirect('orders:order_list')

    return render(request, 'orders/order_confirm_delete.html', {
        'appointment': appointment,
        'user_role': get_user_role(request.user)
    })
