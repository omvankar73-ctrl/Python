document.addEventListener("DOMContentLoaded", () => {
	document.querySelectorAll("[data-quantity-decrease], [data-quantity-increase]").forEach((button) => {
		button.addEventListener("click", () => {
			const controls = button.closest(".quantity-control");
			const input = controls && controls.querySelector("input[type=number]");
			if (!input) return;
			const direction = button.hasAttribute("data-quantity-increase") ? 1 : -1;
			const minimum = Number(input.min || 1);
			const maximum = Number(input.max || 20);
			input.value = Math.min(maximum, Math.max(minimum, Number(input.value || minimum) + direction));
			input.dispatchEvent(new Event("change", { bubbles: true }));
		});
	});
});
