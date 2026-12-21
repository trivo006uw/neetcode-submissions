class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums: number[], target: number): number[] {
        const result: number[] = [];
        for (let i = 0; i < nums.length - 1; i++) {
            for (let j = i + 1; j < nums.length; j++) {
                if (nums.at(i) + nums.at(j) === target) {
                    result.push(i);
                    result.push(j);
                    return result;
                }
            }
        }
    }
}
