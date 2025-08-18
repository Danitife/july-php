<?php
include "../database/database.php";
include "../auth/authorizedUser.php";
include "../auth/getUser.php";
if ($user['role'] != 'admin') {
    header("Location: ../dashboard.php");
    exit();
}
session_start();
if (isset($_SESSION['user'])) {
    $user = $_SESSION['user'];
    print_r($user);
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
    <!-- <form class="w-50 mx-auto mt-4 p-3 rounded shadow" action="../functions/modifyUsers.php?id=<?php echo $user['id'] ?>" method="post"> -->
    <form class="w-50 mx-auto mt-4 p-3 rounded shadow" action="../functions/modifyUsers.php?" method="post">
        <?php if (isset($_GET['error'])) { ?>
            <div class="alert alert-danger"> <?php echo $_GET['error']; ?></div>
        <?php } ?>
        <h1>Update USer</h1>
        <input hidden name="id" value="<?php echo $user['id'] ?>" type="text">
        <div>
            <label for="">First Name</label>
            <input class="form-control" name="first_name" type="text" value="<?php echo $user['first_name']; ?>">
        </div>
        <div>
            <label for="">Middle Name</label>
            <input class="form-control" name="middle_name" type="text" value="<?php echo $user['middle_name']; ?>">
        </div>
        <div>
            <label for="">Last Name</label>
            <input class="form-control" name="last_name" type="text" value="<?php echo $user['last_name']; ?>">
        </div>
        <div>
            <label for="">Email</label>
            <input class="form-control" name="email" type="email" value="<?php echo $user['email']; ?>">
        </div>
        <div>
            <label for="">DOB</label>
            <input class="form-control" name="dob" type="datetime" value="<?php echo $user['dob']; ?>">
        </div>
        <div>
            <label for="">Phone</label>
            <input class="form-control" name="phone" type="text" value="<?php echo $user['phone']; ?>">
        </div>
        <div>
            <label for="">Adress</label>
            <input class="form-control" name="address" type="text" value="<?php echo $user['address']; ?>">
        </div>
        <div>
            <label for="">City</label>
            <input class="form-control" name="city" type="text" value="<?php echo $user['city']; ?>">
        </div>
        <div>
            <label for="">State</label>
            <input class="form-control" name="state" type="text" value="<?php echo $user['state']; ?>">
        </div>
        <button name="editUser" class="btn btn-dark">Update User</button>
    </form>
</body>

</html>