
class FirstUnique {
    private final List<Integer> queue;
    private final Map<Integer, Integer> count;
    private int index;

    public FirstUnique(int[] nums) {
        queue = new ArrayList<>();
        count = new HashMap<>();
        index = 0;
        for (int num : nums) {
            add(num);
        }
    }

    public int showFirstUnique() {
        while (index < queue.size() && count.get(queue.get(index)) > 1) {
            index++;
        }
        return index < queue.size() ? queue.get(index) : -1;
    }

    public void add(int value) {
        queue.add(value);
        count.merge(value, 1, Integer::sum);
    }
}