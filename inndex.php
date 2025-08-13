<!-- Initializing your php file -->
<?php
// Outputing values or data in your browser
// echo print

echo ("Welcome to php Timilehin");
// Variables in PHP
$variable_name = "The value";

// Data type
// String boolean number(int) float(any decimal number) array object NULL
// String => any value in single or double quote is a string
$name = "Daniel boy";
$sentence = 'Amala is the "best" swallow said by ' . $name; // String concatination
echo $sentence;
// Php String methods
// str_word_count()
echo str_word_count($sentence); // Returns the number of words in the string
echo strlen($variable_name); // Returns the length of the string
echo strpos($sentence, 'best'); // Returns the position of the first occurrence of the specified value
echo strrev($sentence);
// $palindrome = "Madam";
echo strrev("madam");
echo str_replace("Daniel", "Timilehin", $sentence);
// print(str_split($name, 2)); uppper, lower, capitalize, trim, splicing


?>