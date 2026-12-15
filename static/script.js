const form = document.getElementById("profileForm");
const message = document.getElementById("message");
const profileCard = document.getElementById("profileCard");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const name = document.getElementById("name").value;
    const bio = document.getElementById("bio").value;
    const image_url = document.getElementById("image_url").value;

    message.textContent = "";
    profileCard.innerHTML = "";

    try {
        const response = await fetch("/profile", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                bio: bio,
                image_url: image_url
            })
        });

        const data = await response.json();

        if (!response.ok) {
            message.textContent = data.error;
            return;
        }

        message.textContent = data.message;

        const profile = data.profile;

        // Create elements safely so user HTML is displayed as text
        const image = document.createElement("img");
        image.src = profile.image_url;
        image.alt = "Profile image";

        const heading = document.createElement("h2");
        heading.textContent = profile.name;

        const paragraph = document.createElement("p");
        paragraph.textContent = profile.bio;

        profileCard.appendChild(image);
        profileCard.appendChild(heading);
        profileCard.appendChild(paragraph);

    } catch (error) {
        message.textContent = "Unable to connect to the server.";
    }
});