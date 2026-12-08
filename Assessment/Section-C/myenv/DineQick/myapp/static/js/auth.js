document.addEventListener("DOMContentLoaded", () => {
	document.querySelectorAll("[data-toggle-password]").forEach((button) => {
		button.addEventListener("click", () => {
			const input = document.getElementById(button.getAttribute("aria-controls"));
			if (!input) return;
			const reveal = input.type === "password";
			input.type = reveal ? "text" : "password";
			button.textContent = reveal ? "Hide" : "Show";
			button.setAttribute("aria-pressed", String(reveal));
		});
	});
});
