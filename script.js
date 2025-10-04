const { createClient } = supabase;

const SUPABASE_URL = "https://hokcoapflqgcqjxyywww.supabase.co";
const SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imhva2NvYXBmbHFnY3FqeHl5d3d3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk1NTgxODQsImV4cCI6MjA3NTEzNDE4NH0.5jZpVCFZ0tQztjw2xJIYJjILhHlKYkllH7uQ5Wmuzu0";

const supabaseClient = createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

const signupForm = document.getElementById('signup-form');
const loginForm = document.getElementById('login-form');
const logoutButton = document.getElementById('logout-button');
const userStatusDiv = document.getElementById('user-status');
const mainContent = document.querySelector('.grid');

signupForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    const email = document.getElementById('signup-email').value;
    const password = document.getElementById('signup-password').value;
    const { error } = await supabaseClient.auth.signUp({ email, password });
    if (error) {
        alert(error.message);
    } else {
        alert('Signup successful, please check your email to verify!');
    }
});

loginForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    const { error } = await supabaseClient.auth.signInWithPassword({ email, password });
    if (error) {
        alert(error.message);
    }
});

logoutButton.addEventListener('click', async () => {
    await supabaseClient.auth.signOut();
});

function updateUserStatusUI(user) {
    if (user) {
        userStatusDiv.innerHTML = `Logged in as: ${user.email}`;
        mainContent.style.display = 'none';
        logoutButton.style.display = 'block';
    } else {
        userStatusDiv.innerHTML = 'You are not logged in.';
        mainContent.style.display = 'grid';
        logoutButton.style.display = 'none';
    }
}

supabaseClient.auth.onAuthStateChange((_event, session) => {
    updateUserStatusUI(session?.user);
});

// Initial check
supabaseClient.auth.getSession().then(({ data: { session } }) => {
    updateUserStatusUI(session?.user)
})