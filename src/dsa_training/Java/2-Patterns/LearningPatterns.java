
import java.util.Scanner;

class LearningPatterns {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.println("Input Size : ");
        int n = 5; // sc.nextInt();

        // Pattern 1
        // *****
        // *****
        // *****
        // *****
        // *****

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                System.out.print("* ");
            }
            System.out.println();
        }




        // Pattern 2
        // *
        // **
        // ***
        // ****

        for(int i = 1; i <= n; i++){
            for(int j = 1; j <= i; j++)
            {
                System.out.print("* ");
            }
            System.out.println();
        }

        // Pattern 3

        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j<=i;j++){
                System.out.print(j);
            }
            System.out.println();
        }

        // Pattern 4

        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j<=i;j++){
                System.out.print(i);
            }
            System.out.println();
        }

        // Pattern 5

        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j <= n - i + 1;j++){
                System.out.print(i);
            }
            System.out.println();
        }

        // Pattern 6

        for(int i = 1; i <= n; i++){
            for(int j = 1; j <= n - i + 1; j++){
                System.out.print(j);
                
            }
            System.out.println();
        }

        // Pattern 7

        for(int i = 1; i <= n; i++){
            for(int j = 1; j <= n - i; j++){
                System.out.print(" ");
                
            }
            for(int j = 1; j <= 2 * i - 1 ; j++){
                System.out.print("*");
                
            }
            System.out.println();
        }

        // Pattern 8

        System.out.println();


        for(int i = n+1 ; i>= 1; i--)
        {
            for(int j = 1; j<= (n + 1) - i; j++)
            {
                System.out.print(" ");
            }
            for(int k = 1; k <= 2 * i - 3; k++)
            {
                System.out.print("*");
            }
            System.out.println();
        }



        // Pattern 9

        for (int i = 1; i <= n; i++) {

            // Spaces
            for (int j = 1; j <= n - i; j++) {
                System.out.print(" ");
            }
            for (int j = 1; j <= 2 * i - 1; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
        for(int i = n+1 ; i>= 1; i--)
        {
            for(int j = 1; j<= (n + 1) - i; j++)
            {
                System.out.print(" ");
            }
            for(int k = 1; k <= 2 * i - 3; k++)
            {
                System.out.print("*");
            }
            System.out.println();
        }
        

        // Pattern 10
        











        sc.close();
    }
}
