from django.core.mail import send_mail
from django.utils import timezone
from django.conf import settings
from .models import Mailing, MailingLog


def send_mailing(mailing_id):
    """
    Основной обработчик отправки писем для конкретной рассылки.
    Выполняет строгую валидацию времени и использует batch для логов.
    """
    try:
        mailing = Mailing.objects.get(pk=mailing_id)
    except Mailing.DoesNotExist:
        return {"status": "error", "message": "Рассылка не найдена в базе данных."}

    now = timezone.now()

    if not (mailing.start_time <= now <= mailing.end_time):
        error_msg = f"Ошибка: Время вызова обработчика ({now.strftime('%d.%m.%Y %H:%M')}) запрещено заданием."

        MailingLog.objects.create(
            mailing=mailing,
            status=MailingLog.STATUS_FAILED,
            server_response=error_msg
        )
        return {"status": "error", "message": error_msg}

    if mailing.is_blocked:
        return {"status": "error", "message": "Рассылка заблокирована менеджером."}

    recipients = mailing.recipients.all()
    if not recipients:
        return {"status": "error", "message": "У рассылки нет получателей."}

    logs_to_create = []

    for client in recipients:
        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.body,
                from_email=getattr(settings, 'EMAIL_HOST_USER', 'noreply@mailing.service'),
                recipient_list=[client.email],
                fail_silently=False,
            )

            logs_to_create.append(
                MailingLog(
                    mailing=mailing,
                    status=MailingLog.STATUS_SUCCESS,
                    server_response=f"Письмо успешно отправлено на адрес {client.email}"
                )
            )
        except Exception as e:
            logs_to_create.append(
                MailingLog(
                    mailing=mailing,
                    status=MailingLog.STATUS_FAILED,
                    server_response=f"Ошибка отправки на {client.email}: {str(e)}"
                )
            )

    if logs_to_create:
        MailingLog.objects.bulk_create(logs_to_create)

    return {"status": "success", "message": f"Обработчик завершил отправку для {len(logs_to_create)} адресатов."}
