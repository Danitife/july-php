<?php
include "auth/authorizedUser.php";
include "./auth/getUser.php";
if (isset($_POST['submit'])) {
    $file_path = "images/";
    $profile_pix = $file_path . basename($_FILES['profile_pix']['name']);
    echo "Got here";
    if (move_uploaded_file($_FILES['profile_pix']['tmp_name'], $profile_pix)) {
        echo "Profile picture updated";
        echo $profile_pix_path;
    }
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
    <?php ?>
    <h1>Welcome to your profile <?php echo $user['middle_name'] ?></h1>
    <?php include "components/navbar.html"  ?>
    <img src="<?php echo $user['profile_pix'] ?>" alt="">
    <form action="profile.php" method="post" enctype="multipart/form-data">
        <input name="profile_pix" type="file">
        <button name="submit" type="submit">Upload</button>
    </form>
</body>

</html>