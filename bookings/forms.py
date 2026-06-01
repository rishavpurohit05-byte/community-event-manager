from django import forms
from .models import Booking, TicketType

class BookingForm(forms.ModelForm):
    ticket_type = forms.ModelChoiceField(
        queryset=TicketType.objects.none(),
        empty_label="Select ticket type",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    quantity = forms.IntegerField(min_value=1, max_value=10, initial=1)

    class Meta:
        model = Booking
        fields = ['ticket_type', 'quantity', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        event = kwargs.pop('event', None)
        super().__init__(*args, **kwargs)
        if event:
            self.fields['ticket_type'].queryset = TicketType.objects.filter(
                event=event, is_active=True
            )
