<?php
// $surname = $_POST['surname'];
// $middle_name = $_POST['middle_name'];
// $last_name = $_POST['last_name'];
// $email = $_POST['email'];
// $dob = $_POST['dob'];
// $password = $_POST['password'];
// echo "The signup email => $email and the password => $password";
// session_start();
// if (isset($_SESSION['email'])) {
//     $regEmail = $_SESSION['email'];
//     $regPassword = $_SESSION['password'];
//     $regSurname = $_SESSION['surname'];

//     echo $regPassword;
// }

// if (isset($_POST['login'])) {
//     $loginEmail = $_POST['login_email'];
//     $loginPassword = $_POST['login_password'];

//     $verify_password = password_verify($loginPassword, $regPassword);
//     echo $verify_password;
//     if ($loginEmail != $regEmail || $loginPassword != $verify_password) {
//         echo "Invalid email or password";
//     } else {
//         echo "Login Successful";
//     }
// }

// true || false => true
// true || true => true
// false || true => true
// false || false => false

// true && false => false
// false && true => false
// false && false => false
// true && true => true

// Help me buy rice || beans


if (isset($_POST['login'])) {
    $email = $_POST['login_email'];
    $password = $_POST['login_password'];

    include "./database/database.php";
    $query = "SELECT email,password FROM users WHERE email = '$email'";
    $response = mysqli_query($database, $query);
    $user = mysqli_fetch_assoc($response);
    print_r($user);
    if ($user) {
        $verify_password = password_verify($password, $user['password']);
        if ($verify_password) {
            $token = bin2hex(random_bytes(16));
            $token_expire = time() + (60 * 5);
            session_start();
            $_SESSION['token'] = $token;
            $_SESSION['token_expire'] = $token_expire;
            $_SESSION['email'] = $email;
            header("Location: dashboard.php");
        } else {
            echo "Invalid password";
        }
    } else {
        echo "Invalid email";
    }
}
// token
// time
// bin2hex
// hex2bin




?>

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.7/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-LN+7fdVzj6u52u30Kp6M/trliBMCMKTyK833zpbD+pXdCLuTusPj697FH4R/5mcr" crossorigin="anonymous">
    <title>Document</title>
</head>

<body>
    <form class="w-50 mx-auto shadow p-3 mt-4" action="login.php" method="post">
        <h1 class="text-primary">Login</h1>

        <div class="mb-3">
            <label for="">Email</label>
            <input name="login_email" type="email" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Password</label>
            <input name="login_password" type="password" class="form-control">
        </div>
        <div>
            <button name="login" class="btn btn-primary">Login</button>
        </div>
        <p>Don't have an account? <a class="text-underline font-bold" href="forms.php">Register</a></p>
    </form>
</body>

</html>