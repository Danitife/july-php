<?php
$surname = $_POST['surname'];
$middle_name = $_POST['middle_name'];
$last_name = $_POST['last_name'];
$email = $_POST['email'];
$dob = $_POST['dob'];
$password = $_POST['password'];

if (empty($surname) || empty($email) || empty($password)) {
    header("Location: forms.php?error=All input fields are required");
    die();
    // echo "All input fields are required";
}
// check if it is a valid email
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    header("Location: forms.php?error=Invalid Email");
    // echo "Invalid email";
    die();
}
// Validate our password
if (strlen($password) < 8) {
    echo "Password must be at least 8 characters long";
    return;
    // die("Password must be at least 8 characters long");
    // exit()
}
if (!preg_match("/[a-z]/", $_POST['password'])) {
    echo "Password must contain at least one lowercase letter";
}
if (!preg_match("/[A-Z]/", $_POST['password'])) {
    echo "Password must contain at least one uppercase letter";
}
if (!preg_match("/[0-9]/", $_POST['password'])) {
    echo "Password must contain at least one number";
}
if (!preg_match("/[@&_#!.*]/", $_POST['password'])) {
    echo "Password must contain at least one symbol";
}

$hashed_pass = password_hash($_POST['password'], PASSWORD_DEFAULT);

include "../database/database.php";
$query = "INSERT INTO users (first_name, middle_name, last_name, email, password, dob) 
    VALUES ('$surname', '$middle_name', '$last_name', '$email', '$hashed_pass', '$dob')";

$response = mysqli_query($database, $query);
if ($response) {
    header("Location: ../login.php");
} else {
    if (mysqli_errno($database) == 1062) {
        header("Location: ../forms.php?error=User already exists");
        die();
    }
    echo "Error creating user" . mysqli_error($database) . mysqli_errno($database);
}
// SESSION
// session_start();
// $_SESSION['surname'] = $surname;
// $_SESSION['email'] = $email;
// $_SESSION['password'] = $hashed_pass;

// header("Location: login.php");

// Use the password_hash method to hash the user's password
// At successful registration, echo Registration successful
// "daniel" < 8;
// strlen("daniel") < 8;
// echo(strlen("daniel"))
// Regex
