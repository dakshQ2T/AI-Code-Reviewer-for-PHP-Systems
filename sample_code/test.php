<?php

// Simple PHP class with intentional issues

class User {
    public $name;
    private $email;

    // Constructor has no type hints (bad practice)
    function __construct($name, $email) {
        $this->name = $name;
        $this->email = $email;
    }

    // Violates encapsulation (accessing private property outside class)
    public function printEmail() {
        echo $this->email;
    }

    // Unused variable (PHPStan should detect)
    public function greet() {
        $unusedVar = "Hello";
        echo "Hi " . $this->name;
    }

    // Tight coupling (violates SOLID)
    public function sendWelcomeEmail($mailer) {
        $mailer->send("Welcome " . $this->name);
    }
}

// Calling without creating instance properly
$user = new User("Alice");  // Missing argument
$user->printEmail();