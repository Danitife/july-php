<?php
include "authorizedUser.php";
include "../JulyClass/database/database.php";
$email = $_SESSION['email'];
$query = "SELECT * FROM users WHERE email = '$email'";
try {
    $response = mysqli_query($database, $query);
    $user = mysqli_fetch_assoc($response);
} catch (\Throwable $th) {
    echo $th;
    echo "Error" . mysqli_error($database);
}