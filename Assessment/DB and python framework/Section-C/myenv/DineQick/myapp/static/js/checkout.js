document.addEventListener("DOMContentLoaded", () => {
	const deliveryOptions = document.querySelectorAll("[data-delivery-time]");
	const scheduledField = document.querySelector("[data-scheduled-field]");
	const scheduledInput = document.querySelector("[data-scheduled-input]");
	if (!deliveryOptions.length || !scheduledField || !scheduledInput) return;
	const updateScheduledField = () => {
		const scheduled = document.querySelector('[data-delivery-time="scheduled"]').checked;
		scheduledField.hidden = !scheduled;
		scheduledInput.required = scheduled;
	};
	deliveryOptions.forEach((option) => option.addEventListener("change", updateScheduledField));
	updateScheduledField();
});
