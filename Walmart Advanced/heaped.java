import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;


public class heaped {

    private final List<Integer> heap;
    private final int powerOfTwo;
    private final int numChildren;

    public PowerOfTwoMaxHeap(int pow){
        if(powerOfTwo < 1){
            throw new IllegalArgumentException(
                "The powerOfTwo variable must be atleast 1."
            );
        }

        this.heap = new ArrayList<>();
        this.powerOfTwo = powerOfTwo;
        this.numChildren = 1 << powerOfTwo;
    }

    public void insert(int val){
        heap.add(val);
        heapifyUp(heap.size() - 1);
    }

    public int popMax(){
        if(isEmpty()){
            throw new NoSuchElementException(
                "Heap is empty!"
            );
        }

        int maxVal = heap.get(0);

        int lastElement = heap.remove(heap.size() - 1);

        if(!isEmpty()){
            heap.set(0, lastElement);
            heapifyDown(0);
        }

        return maxVal;
    }

    private void heapifyUp(int index){
        int currentIndex = index;
        while(currentIndex > 0 && 
            heap.get(currentIndex) >
            heap.get(getParentIndex(currentIndex))){
                int parentIndex = getParentIndex(currentIndex);
                swap(currentIndex, parentIndex);
                currentIndex = parentIndex;
            }
    }

    private void heapifyDown(int index){
        int currentIndex = index;

        while(true){
            int largestChildIndex = -1;
            int maxChildValue = Integer.MIN_VALUE;

            int firstChildIndex = getFirstChildIndex(currentIndex);
            for(int i = 0; i < numChildren; i++){
                int childIndex = firstChildIndex + i;
                if(childIndex < heap.size()){
                    if(heap.get(childIndex) > maxChildValue){
                        maxChildValue = heap.get(childIndex);
                        largestChildIndex = childIndex;
                    }
                }
                else{
                    break;
                }
            }

            if(largestChildIndex != -1 && heap.get(largestChildIndex) > heap.get(currentIndex)){
                swap(currentIndex, largestChildIndex);

                currentIndex = largestChildIndex;
            }
            else{
                break;
            }
        }
    }

    private int getParentIndex(int childIndex){
        return (childIndex - 1) / numChildren;
    }

    private int getFirstChildIndex(int parentIndex){
        return numChildren * parentIndex + 1;
    }

    private void swap(int index1, int index2){
        int temp = heap.get(index1);
        heap.set(index1, heap.get(index2));
        heap.set(index2, temp);
    }

    public int size(){
        return heap.size();
    }

    public boolean isEmpty(){
        return heap.isEmpty();
    }
}