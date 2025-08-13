<?php
// $database = mysqli_connect("localhost", "root", "", "car_rental");

// if (mysqli_connect($database)) {
//     echo "Connected to database";
// } else {
//     echo "Not connected to database => " . mysqli_connect_error();
// }
include "./database/database.php"; // database.php is the file that contains the database connection settings

if (isset($_POST['register'])) {
    $surname = $_POST['surname'];
    $middle_name = $_POST['middle_name'];
    $last_name = $_POST['last_name'];
    $email = $_POST['email'];
    $dob = $_POST['dob'];
    echo $surname;
}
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
    <!-- Your form must have a method -->
    <!-- Specify where the form data would be processed => action attribute -->
    <form class="w-50 mx-auto shadow p-3 mt-4" action="auth/processRegister.php" method="post">
        <?php if (isset($_GET['error'])) {
            echo '<div class="alert alert-danger">' . $_GET['error'] . '</div>';
        } ?>
        <h1 class="text-primary">Register</h1>
        <div class="mb-3">
            <label for="">Surname</label>
            <input name="surname" type="text" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Middle Name</label>
            <input name="middle_name" type="text" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Last Name</label>
            <input name="last_name" type="text" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Email</label>
            <input name="email" type="email" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">DOB</label>
            <input name="dob" type="date" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Password</label>
            <input name="password" type="password" class="form-control">
        </div>
        <div class="mb-3">
            <label for="">Confirm Password</label>
            <input name="c_password" type="password" class="form-control">
        </div>
        <div>
            <button name="register" class="btn btn-primary">Register</button>
        </div>
        <p>Already have an account? <a class="text-underline font-bold" href="login.php">Login</a></p>
    </form>
</body>

</html>