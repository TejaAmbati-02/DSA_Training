
import java.util.Arrays;

// This is a single line comment

/*
   This is a
   multi-line comment
*/

class Test{
    int age;
    public void assignAge(int num){
        age = num;
    }
}


class Test1{
    public int sum(int a, int b){
        return a+b;
    }
}


class BankAccount {
    private int balance;  // Private variable (data hiding)

    // Public method to access the balance
    public int getBalance() {
        return balance;
    }

    // Public method to modify the balance
    public void setBalance(int newBalance) {
        balance = newBalance;
    }
}

// Base class
class Vehicle1{
    final private String VehicleNumber;

    public Vehicle1(String VehicleNumber) {
        this.VehicleNumber = VehicleNumber;
    }

    public void honk() {
        System.out.println("Honk !!!!!!!!!!!");
    }

    public void printVehicleNumber() {
        System.out.println(VehicleNumber);
    }
}

// Derived class
class Car extends Vehicle1{
    public Car(String CarNumber) {
        super(CarNumber);
    }
}

// Derived class
class Bus extends Vehicle{
    public Bus(String BusNumber) {
        super(BusNumber);
    }
}





// Base class
class Vehicle {
    final private String VehicleNumber;

    public Vehicle(String VehicleNumber) {
        this.VehicleNumber = VehicleNumber;
    }

    public void honk() {
        System.out.println("Honk !!!!!!!!!!!");
    }

    public void printVehicleNumber() {
        System.out.println(VehicleNumber);
    }
}

// Derived class
class Car1 extends Vehicle{
    public Car1(String CarNumber) {
        super(CarNumber);
    }

    @Override
    public void honk() {
        System.out.println("Car Honk !!!!!!!");
    }
}


abstract class Animal {
    // Abstract method (no implementation)
    abstract void sound();

    // Regular method
    void sleep() {
        System.out.println("This animal sleeps.");
    }
}

// Subclass providing implementation for abstract method
class Dog extends Animal {

    @Override
    void sound() {
        System.out.println("Dog barks.");
    }
}

interface Animal1 {
    void sound(); // Abstract method (no body)
}

// Class implementing the interface
class Dog1 implements Animal1 {
    @Override
    public void sound() {
        System.out.println("Dog barks.");
    }
}





class Basics {
    public static void main(String[] args) {
        System.out.println("Hello World");

        String s1 = "Hello";
        char[] arr = {'W', 'o', 'r', 'l', 'd'};
        String s2 = new String(arr); // char array to string
        System.out.println(s2);
        System.out.println(s1 + " "+ s2);
        System.out.println(s1.charAt(2));
        System.out.println(s1.length());
        System.out.println(s1.substring(0, 2));
        System.out.println(s1.equals("Hello"));

//        Scanner sc = new Scanner(System.in);
//        int age = sc.nextInt();
//        String name = sc.next();
//        System.out.println(name+" is "+ age);
//        sc.close();

        int myInt = 9;
        double myDouble = myInt;
        int heavtInt = (int)9.78;
        System.out.println(heavtInt);


        final float PI = 3.14f;
        // PI = 3.15f; // This will cause an error

        int[] scores = {90, 80, 70};
        System.out.println(scores.length);
        System.out.println(scores[0]);
        System.out.println(scores[1]);

        for(int i : scores){
            System.out.println(i);
        }

        int[][] matrix = {{1,2,3},{4,5,6},{7,8,9}};
        System.out.println(matrix.length);
        System.out.println(matrix[0].length);
        System.out.println(Arrays.toString(matrix[0]));
        System.out.println(matrix[0][0]);



        int marks = 85;
        if (marks > 90) {
            System.out.println("A");
        } else if (marks > 80) {
            System.out.println("B");
        } else {
            System.out.println("C");
        }

        int day = 2;
        switch(day){
            case 1 -> System.out.println("Monday");
            case 2 -> System.out.println("Tuesday");
            case 3 -> System.out.println("Wednesday");
            case 4 -> System.out.println("Thursday");
            case 5 -> System.out.println("Friday");
            case 6 -> System.out.println("Saturday");
            case 7 -> System.out.println("Sunday");
            default -> System.out.println("Invalid day");
        }


        //        switch(day){
        //     case 1:
        //         System.out.println("Monday");
        //         break;
        //     case 2:
        //         System.out.println("Tuesday");
        //         break;
        //     case 3:
        //         System.out.println("Wednesday");
        //         break;
        //     case 4:
        //         System.out.println("Thursday");
        //         break;
        //     case 5:
        //         System.out.println("Friday");
        //         break;
        //     case 6:
        //         System.out.println("Saturday");
        //         break;
        //     case 7:
        //         System.out.println("Sunday");
        //         break;
        //     default:
        //         System.out.println("Invalid day");
        // }






        for(int i = 0; i < 5; i++){
            System.out.println(i);
        }

        int i = 0;
        while(i < 5){
            System.out.println(i);
            i++;
        }

        int i1 = 0;
        do{
            System.out.println(i);
            i1++;
        }while(i1 < 5);

        try{
            int[] muNumber = {1,2,3};
            System.out.println(muNumber[10]);
        }catch (Exception e){
            System.out.println("Something went wrong");
        } finally {
            System.out.println("The 'try catch' is finished");
        }


        // OOPS

        Test test = new Test();
        test.assignAge(10);

        Test test2 = new Test();
        test2.assignAge(50);


        System.out.println(test.age);
        System.out.println(test2.age);


        Test1 test12 = new Test1();
        int sum = test12.sum(10, 15);
        System.out.println(sum);

        Car car = new Car("AB12CD2345");
        car.printVehicleNumber();
        car.honk();

        Bus bus = new Bus("XY23MN5678");
        bus.printVehicleNumber();
        bus.honk();



        Car1 car1 = new Car1("AB12CD2345");
        car1.printVehicleNumber();
        car1.honk();

        Bus bus1 = new Bus("XY23MN5678");
        bus1.printVehicleNumber();
        bus1.honk();
    }
}