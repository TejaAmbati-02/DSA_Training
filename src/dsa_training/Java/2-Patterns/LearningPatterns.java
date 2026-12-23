
import java.util.Scanner;

class LearningPatterns {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.println("Input Size : ");
        int n = sc.nextInt();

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


        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j<=i;j++){
                System.out.print(j);
            }
            System.out.println();
        }
        
        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j<=i;j++){
                System.out.print(i);
            }
            System.out.println();
        }

        for(int i = 1; i <= n ; i++)
        {
            for(int j = 1; j <= n - i + 1;j++){
                System.out.print(i);
            }
            System.out.println();
        }












        sc.close();
    }
}
