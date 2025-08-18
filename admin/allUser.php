<?php
include "../database/database.php";
include "../auth/authorizedUser.php";
include "../auth/getUser.php";
if ($user['role'] != 'admin') {
    header("Location: ../dashboard.php");
}

$query = "SELECT * FROM users";
$result = mysqli_query($database, $query);
// $users = mysqli_fetch_assoc($result);
$users = mysqli_fetch_all($result, MYSQLI_ASSOC);


?>
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>

<body>
    <h1>All Users</h1>
    <table>
        <thead>
            <tr>
                <th>S/N</th>
                <th>User Id</th>
                <th>Name</th>
                <th>Email</th>
                <th>DOB</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            <?php foreach ($users as $key => $user) { ?>
                <tr>
                    <td><?php echo $key + 1 ?></td>
                    <td><?php echo $user['id'] ?></td>
                    <td><?php echo $user['first_name'] . " " . $user['middle_name'] . " " . $user['last_name'] ?></td>
                    <td><?php echo $user['email'] ?></td>
                    <td><?php echo $user['dob'] ?></td>
                    <td>
                        <button>View User</button>
                        <form action="../functions/modifyUsers.php?id=<?php echo $user['id'] ?>" method="post">
                            <button name="updateUser">Update User</button>
                        </form>
                        <form action="../functions/modifyUsers.php?id=<?php echo $user['id'] ?>" method="post">
                            <button name="delUser">Del User</button>
                        </form>
                    </td>
                </tr>
            <?php } ?>
        </tbody>
    </table>

</body>

</html>