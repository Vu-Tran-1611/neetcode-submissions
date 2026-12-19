class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        mp = {}
        mp[node] = Node(node.val)

        # visited = set()
        stack = [node]

        while stack:
            curr = stack.pop()

            # if curr in visited:
            #     continue


            for neigh in curr.neighbors:
                if neigh not in mp:
                    mp[neigh] = Node(neigh.val)
                    stack.append(neigh)


                mp[curr].neighbors.append(mp[neigh])


        return mp[node]