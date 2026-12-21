
import java.util.*;

class Data{
    private Integer num;
    private String name;
    private InternalData internalData;

    Data(Integer _num, String _name, int _revenue){
        this.num = _num;
        this.name = _name;
        this.internalData = new InternalData(_revenue);
    }

    public void setNum(Integer _num){
        this.num = _num;
    }

    public void setName(String _name){
        this.name = _name;
    }


    public int getNum(){
        return this.num;
    }


    public String getName(){
        return this.name;
    }




}



class InternalData{
    public Integer revenue;
    InternalData(Integer _revenue) {
        this.revenue = _revenue;
    }
}


class LearningCollections{

    public static void main(String[] args){
        // Data dataObj = new Data(9, "Teja", 10000000);
        // Data dataObj2 = new Data(9, "Sai", 100000000);

        // dataObj.setName("Amabti");

        // System.out.println(dataObj.getName());



        // Collection 
        ArrayList<Integer> aList = new ArrayList<>();
        aList.add(10);
        aList.add(16);
        aList.add(20);
        aList.add(12);

        System.out.println(aList);
        System.out.println(aList.size());
        System.out.println(aList.get(3));
        System.out.println(aList.remove(2));
        System.err.println(aList);
        aList.add(1, 17);
        System.err.println(aList);
        System.err.println(aList.contains(17));
        aList.clear();
        System.err.println(aList);




        System.out.println("======Linked List========");
        LinkedList<Integer> ll = new LinkedList<>();
        ll.add(1);
        ll.add(2);
        ll.addFirst(3);
        System.out.println(ll);
        ll.addLast(4);
        System.out.println(ll);
        ll.removeFirst();
        System.out.println(ll);
        ll.removeLast();
        System.out.println(ll);
        System.out.println(ll.getFirst());
        System.out.println(ll);
        System.out.println(ll.getLast());
        System.out.println(ll.size());


        System.out.println(ll.contains(6));


        System.out.println("======Stack========");
        Stack<Integer> st = new Stack<>();
        st.push(2);
        st.push(4);
        st.push(6);
        System.out.println(st);
        System.out.println(st.peek());
        st.pop();
        System.out.println(st.peek());
        st.isEmpty();


        System.out.println("======Vector========");
        Vector<Integer> vec = new Vector<>();
        vec.add(2);
        vec.add(4);
        vec.add(6);

        System.out.println(vec.capacity());

        System.out.println("======HashSet========");
        HashSet<Integer> hs = new HashSet<>();
        hs.add(1);
        hs.add(2);
        hs.add(1);
        hs.add(0);
        System.out.println(hs);
        hs.remove(2);
        System.out.println(hs);
        for(var num: hs){
            System.out.println(num);
        }

        System.out.println("======TreeSet========");

        TreeSet<Integer> ts = new TreeSet<>();
        ts.add(1);
        ts.add(2);
        ts.add(0);
        ts.add(-1);
        ts.add(-2);

        for(var num:ts){
            System.out.println(num);
        }

        TreeSet<Integer> ts1 = new TreeSet<>();
        ts1.add(12);
        ts1.add(9);
        ts1.add(1);
        ts1.add(4);
        System.out.println(ts1);
        System.out.println(ts1.floor(8)); // <= 8
        System.out.println(ts1.ceiling(8)); // >= 8
        
        for(var value: ts1){
            System.out.println(value);
        }

        ArrayDeque<Integer> adq = new ArrayDeque<>();
        adq.offer(2);
        adq.offer(6);
        adq.offer(9);
        adq.offer(10);

        System.out.println(adq);
        System.out.println(adq.peek());
        adq.poll();
        System.out.println(adq);
        System.out.println(adq.size());



        System.out.println("======Priority Queue========");

        PriorityQueue<Integer> pq = new PriorityQueue<>();
        pq.offer(1);
        pq.offer(0);
        pq.offer(5);
        pq.offer(4);
        System.out.println(pq);
        System.out.println(pq.peek());
        pq.poll();
        System.out.println(pq.peek());
        System.out.println(pq);
        pq.poll();
        System.out.println(pq.peek());
        System.out.println(pq);


        while(!pq.isEmpty()){
            System.out.println(pq.peek());
            pq.poll();

        }


        System.out.println("======HashMap========");

        HashMap<Integer, String> mp = new HashMap<>();
        mp.put(1, "value");
        mp.put(2, "John");
        mp.put(3, "Jockey");
        System.out.println(mp);
        System.out.println(mp.get(2));
        System.out.println(mp.size());
        System.out.println(mp.remove(2));
        System.out.println(mp);


        System.out.println("======TreeMap========");

        TreeMap<Integer, String> tmp = new TreeMap<>();
        tmp.put(1, "value");
        tmp.put(2, "John");
        tmp.put(3, "Jockey");
        System.out.println(tmp);
        System.out.println(tmp.get(2));
        System.out.println(tmp.size());
        System.out.println(tmp.remove(2));
        System.out.println(tmp);
        System.out.println(tmp.ceilingKey(2));
        System.out.println(tmp.floorKey(2));
        Set<Integer> st1 = tmp.keySet();
        System.out.println(st1);

        System.out.println("======Iterator========");

        ArrayList<Integer> al = new ArrayList<>();
        al.add(1);
        al.add(5);
        al.add(4);


        // for(var num:al){
        //     System.out.println(num);

        // }

        // Iterator<Integer> iterator = al.iterator();
        // while(iterator.hasNext()){
        //     Integer num = iterator.next();
        //     System.out.println(num);
        // }

        Collections.sort(al);
        System.out.println(al);

        System.out.println(Collections.min(al));

        System.out.println(Collections.max(al));

        Collections.reverse(al);
        System.out.println(al);


        System.out.println(Collections.frequency(al, 9));



        int nums_pow = (int) Math.pow(2, 5);
        System.out.println(nums_pow);


        System.out.println("======Comparator(\"======");
        Collections.sort(al, new Comparator<Integer>(){
        @Override
        public int compare(Integer num1, Integer num2){
            if(num1 < num2){
                return 1;
            }else if(num1 > num2){
                return -1;
            }else{
                return 0;
            }
        }
        });

        System.out.println(al);

        Collections.sort(al, (num1, num2) -> num1 - num2);
        System.out.println(al);


    }
}