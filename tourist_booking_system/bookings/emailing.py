import logging
from email.utils import formataddr

from django.conf import settings
from django.core.mail import EmailMessage
from django.utils import timezone

logger = logging.getLogger(__name__)


def send_booking_confirmation_email(*, booking) -> None:
    """
    Send a booking confirmation email.

    This must never raise to avoid breaking the booking flow.
    """
    try:
        if not getattr(booking, "contact_email", None):
            return

        attraction = getattr(booking, "attraction", None)
        attraction_name = getattr(attraction, "name", "") or ""
        attraction_location = getattr(attraction, "location", "") or ""
        opening_hours = getattr(attraction, "opening_hours", "") or ""

        subject_prefix = getattr(settings, "EMAIL_SUBJECT_PREFIX", "")
        subject = f"{subject_prefix}预约成功通知 - 订单号 {booking.id}"

        from_name = getattr(settings, "DEFAULT_FROM_NAME", "") or ""
        from_email = getattr(settings, "DEFAULT_FROM_EMAIL", "") or None
        if from_email and from_name:
            from_email = formataddr((from_name, from_email))

        paid_at = getattr(booking, "paid_at", None)
        paid_at_display = (
            timezone.localtime(paid_at).strftime("%Y-%m-%d %H:%M:%S") if paid_at else "未记录"
        )

        visit_date = getattr(booking, "visit_date", None)
        visit_date_display = visit_date.strftime("%Y-%m-%d") if visit_date else ""

        adult_count = getattr(booking, "adult_count", 0) or 0
        child_count = getattr(booking, "child_count", 0) or 0
        student_count = getattr(booking, "student_count", 0) or 0
        total_visitors = adult_count + child_count + student_count

        lines = [
            "您好，您的景点预约已成功！",
            "",
            f"订单号：{booking.id}",
            f"景点：{attraction_name}",
            f"地点：{attraction_location}",
            f"预约日期：{visit_date_display}",
            f"人数：{total_visitors}（成人 {adult_count}，儿童 {child_count}，学生 {student_count}）",
            f"金额：{getattr(booking, 'total_price', '')}",
            f"支付时间：{paid_at_display}",
        ]

        if opening_hours:
            lines.append(f"开放时间：{opening_hours}")

        contact_phone = getattr(booking, "contact_phone", "") or ""
        if contact_phone:
            lines.append(f"联系电话：{contact_phone}")

        notes = (getattr(booking, "notes", "") or "").strip()
        if notes:
            lines += ["", f"备注：{notes}"]

        lines += [
            "",
            "如需取消预约，请登录系统在“我的预约”中操作。",
        ]

        EmailMessage(
            subject=subject,
            body="\n".join(lines),
            from_email=from_email,
            to=[booking.contact_email],
        ).send(fail_silently=False)
    except Exception:
        logger.exception("Failed to send booking confirmation email (booking_id=%s)", getattr(booking, "id", None))
