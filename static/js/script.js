const form = document.getElementById("profile-form");
const nameInput = document.getElementById("name");
const bioInput = document.getElementById("bio");
const imageInput = document.getElementById("image_url");
const submitButton = document.getElementById("submit-button");
const formMessage = document.getElementById("form-message");
const bioCounter = document.getElementById("bio-counter");

const fields = {
  name: { input: nameInput, error: document.getElementById("name-error") },
  bio: { input: bioInput, error: document.getElementById("bio-error") },
  image_url: { input: imageInput, error: document.getElementById("image_url-error") }
};

bioInput.addEventListener("input", () => {
  bioCounter.textContent = `${bioInput.value.length} / 300`;
});

function clearErrors() {
  Object.values(fields).forEach(({ input, error }) => {
    input.classList.remove("invalid");
    error.textContent = "";
  });
  formMessage.className = "form-message";
  formMessage.textContent = "";
}

function showErrors(errorData) {
  if (errorData && errorData.fields) {
    Object.entries(errorData.fields).forEach(([field, message]) => {
      if (fields[field]) {
        fields[field].input.classList.add("invalid");
        fields[field].error.textContent = message;
      }
    });
  }
  formMessage.className = "form-message error";
  formMessage.textContent = (errorData && errorData.error) || "Unable to create your profile. Please try again.";
}

function renderProfile(profile) {
  // User-controlled strings are assigned with textContent, never innerHTML.
  document.getElementById("card-name").textContent = profile.name;
  document.getElementById("card-bio").textContent = profile.bio;

  const image = document.getElementById("profile-image");
  const placeholder = document.getElementById("avatar-placeholder");
  image.onload = () => {
    image.classList.remove("hidden");
    placeholder.classList.add("hidden");
  };
  image.onerror = () => {
    image.classList.add("hidden");
    placeholder.classList.remove("hidden");
    placeholder.textContent = profile.name.trim().charAt(0).toUpperCase() || "P";
  };
  image.src = profile.image_url;
  placeholder.textContent = profile.name.trim().charAt(0).toUpperCase() || "P";
  document.getElementById("preview-caption").textContent = "Your profile card is ready.";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearErrors();

  const payload = {
    name: nameInput.value,
    bio: bioInput.value,
    image_url: imageInput.value
  };

  submitButton.disabled = true;
  submitButton.querySelector("span:first-child").textContent = "Creating your profile...";

  try {
    const response = await fetch("/profile", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    let result;
    try {
      result = await response.json();
    } catch {
      throw new Error("The server returned an unreadable response.");
    }

    if (!response.ok) {
      showErrors(result);
      return;
    }

    if (!result.profile || typeof result.profile.name !== "string") {
      throw new Error("The server response did not contain a valid profile.");
    }

    renderProfile(result.profile);
    formMessage.className = "form-message success";
    formMessage.textContent = "Success! Your profile card has been created.";
  } catch (error) {
    formMessage.className = "form-message error";
    formMessage.textContent = error.message || "Network error. Please check your connection and try again.";
  } finally {
    submitButton.disabled = false;
    submitButton.querySelector("span:first-child").textContent = "Create my profile";
  }
});
