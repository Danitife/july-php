<?php
if (isset($_POST['register'])) {
    $username = $_POST['name'];
    $email = $_POST['email'];
    $password = $_POST['password'];

    if (empty($username)) {
        header("Location: register.php?error=Username cannot be empty");
        // echo "Username cannot be empty";
        exit();
        // die("Username cannot be empty");
    }
    if (strlen($username) < 3) {
        header("Location: register.php?error=Username too short");
        // echo "Username too short";
        exit();
    }
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        echo "The email is not valid";
        exit();
    }
    session_start();
    $_SESSION['username'] = $username;
    $_SESSION['email'] = $email;
    $_SESSION['password'] = $password;
    header("Location: userLogin.php");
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
<!-- REQUEST METHOD -->

<body>
    <form class="w-50 mx-auto mt-4 p-3 rounded shadow" action="register.php" method="post">
        <?php if (isset($_GET['error'])) { ?>
            <div class="alert alert-danger"> <?php echo $_GET['error']; ?></div>
        <?php } ?>
        <h1>Register</h1>
        <div>
            <label for="">Username</label>
            <input class="form-control" name="name" type="text">
        </div>
        <div>
            <label for="">Email</label>
            <input class="form-control" name="email" type="email">
        </div>
        <div>
            <label for="">Password</label>
            <input class="form-control" name="password" type="text">
        </div>
        <div>
            <label for="">DOB</label>
            <input class="form-control" name="dob" type="date">
        </div>
        <div>
            <label for="">Phone</label>
            <input class="form-control" name="phone" type="text">
        </div>
        <div>
            <label for="">Adress</label>
            <input class="form-control" name="address" type="text">
        </div>
        <div>
            <label for="">City</label>
            <input class="form-control" name="city" type="text">
        </div>
        <div>
            <label for="">State</label>
            <input class="form-control" name="state" type="text">
        </div>
        <button name="register" class="btn btn-dark">Register User</button>
    </form>
</body>

</html>