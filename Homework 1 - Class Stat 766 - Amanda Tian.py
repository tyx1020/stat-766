#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Question 1: 

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle == "":
            return 0

        n = len(haystack)
        m = len(needle)
        
        for i in range(n - m + 1):
            if haystack[i:i+m] == needle:
                return i  
        
        return -1

s = Solution()
print(s.strStr("copydestination", "des")) 
print(s.strStr("copydestination", "esd")) 


# In[3]:


# Question 2
class Solution:
    def slowMerge(self, lists: list[list[int]]) -> list[int]:
        merged = lists[0] + lists[1]
        merged.sort()
        return merged

s = Solution()
print(s.slowMerge([[1,4,5],[1,3,4,6]]))  


# In[4]:


# Question 3 
class Solution:
    def MergeSort(self, lists: list[list[int]]) -> list[int]:
        X = lists[0]
        Y = lists[1]
        Z = []
        j = 0  # X的索引
        k = 0  # Y的索引
        
        # 当两个列表都没遍历完
        while j < len(X) and k < len(Y):
            if X[j] < Y[k]:
                Z.append(X[j])
                j += 1
            else:
                Z.append(Y[k])
                k += 1
        
        # 如果 X 还有剩余元素
        while j < len(X):
            Z.append(X[j])
            j += 1
        
        # 如果 Y 还有剩余元素
        while k < len(Y):
            Z.append(Y[k])
            k += 1
        
        return Z

# 测试
s = Solution()
print(s.MergeSort([[1,4,5],[1,3,4,6]]))  # 输出 [1,1,3,4,4,5,6]


# In[13]:


# Question 4: 
import pandas as pd

# 读取 Customers 表
customers_df = pd.read_csv(r"C:\Users\Amanda\Desktop\Statistics\Stat 766\homework1\Customers.csv")
# 读取 Orders 表
orders_df = pd.read_csv(r"C:\Users\Amanda\Desktop\Statistics\Stat 766\homework1\Orders.csv")

# 查看前几行，确认读入正确
print(customers_df.head())
print(orders_df.head())

import pandas as pd

class Solution:
    def find_customers(self, customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
        # 1. 找出所有下过订单的 customerId
        ordered_ids = orders['customerId'].unique()
        
        # 2. 选出没有下过订单的客户
        no_order_customers = customers[~customers['id'].isin(ordered_ids)]
        
        # 3. 返回 DataFrame，只保留 name 列，列名改为 'Customers'
        return pd.DataFrame({'Customers': no_order_customers['name'].values})

# 测试数据
customers_df = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'name': ['Joe', 'Henry', 'Sam', 'Max']
})

orders_df = pd.DataFrame({
    'id': [1, 2],
    'customerId': [3, 1]
})

# 调用函数
sol = Solution()
result = sol.find_customers(customers_df, orders_df)

# 打印效果
print(result)


# In[15]:


# Question 5 
import pandas as pd
# 读取 Customers 表
customers_df = pd.read_csv(r"C:\Users\Amanda\Desktop\Statistics\Stat 766\homework1\employee.csv")

class Solution:
    def find_managers(self, employee: pd.DataFrame) -> pd.DataFrame:
        # 1. 统计每个 managerId 的直接下属数量
        report_counts = employee.groupby('managerId').size()
        
        # 2. 筛选出下属 >= 5 的 managerId
        managers_ids = report_counts[report_counts >= 5].index
        
        # 3. 找到对应的经理名字
        managers = employee[employee['id'].isin(managers_ids)][['name']]
        
        return managers

# 测试数据
employee_df = pd.DataFrame({
    'id': [101,102,103,104,105,106],
    'name': ['John','Dan','James','Amy','Anne','Ron'],
    'department': ['A','A','A','A','A','B'],
    'managerId': [None,101,101,101,101,101]
})

sol = Solution()
result = sol.find_managers(employee_df)

# 打印结果
print(result.to_string(index=False))


# In[ ]:




