class Solution {
    public int numUniqueEmails(String[] emails) {
        Set<String>res=new HashSet<>();
        for(String i:emails){
            String []part=i.split("@");
            String[] local=part[0].split("\\+");
            String clean=local[0].replace(".","");
            res.add(clean+"@"+part[1]);
        }
       return res.size(); 
    }
}