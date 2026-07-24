from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "screening",
            "seat",
            "guest_name",
        ]

        widgets = {
            "screening": forms.Select(),
            "seat": forms.Select(),
            "guest_name": forms.TextInput(
                attrs={
                    "placeholder": "Enter your name",
                }
            ),
        }

    def clean_guest_name(self):
        guest_name = self.cleaned_data.get("guest_name", "").strip()

        if not guest_name:
            raise forms.ValidationError("Please enter your name.")

        if len(guest_name) > 100:
            raise forms.ValidationError(
                "The name must be 100 characters or fewer."
            )

        return guest_name

    def clean(self):
        cleaned_data = super().clean()

        screening = cleaned_data.get("screening")
        seat = cleaned_data.get("seat")

        if screening and seat:
            if seat.hall != screening.hall:
                raise forms.ValidationError(
                    "The selected seat does not belong to the screening hall."
                )

            already_booked = Booking.objects.filter(
                screening=screening,
                seat=seat,
            )

            if self.instance.pk:
                already_booked = already_booked.exclude(
                    pk=self.instance.pk
                )

            if already_booked.exists():
                raise forms.ValidationError(
                    "This seat has already been booked."
                )

        return cleaned_data
